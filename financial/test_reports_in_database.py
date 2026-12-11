"""The busy-year speed-up adds figures up in the database; they must equal what the old
line-by-line way gave (revenue, cost, profit, tax) and the long reports must still carry
the totals of every row while showing only the latest ones."""
from decimal import Decimal as D

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from crm.models import Customer
from financial.reports import profitability, sales_analytics
from products.models import Category, Product, StockTransaction, Warehouse
from sales.models import Order, OrderItem, orders_vat_total


class ReportsAddUpInTheDatabaseTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_superuser('rep_owner', password='x')
        cls.customer = Customer.objects.create(first_name='A', last_name='B', phone='REP1')
        branch = Warehouse.objects.filter(is_active=True).first() or Warehouse.objects.first()
        cat = Category.objects.create(name='Drinks')
        cls.coffee = Product.objects.create(name='Coffee', sku='RC1', category=cat, cost_price=D('4'),
                                            price_retail=D('10'), price_semi_wholesale=D('10'), price_wholesale=D('10'))
        cls.latte = Product.objects.create(name='Latte', sku='RL1', category=cat, cost_price=D('6'),
                                           price_retail=D('15'), price_semi_wholesale=D('15'), price_wholesale=D('15'))
        for product, qty, price in ((cls.coffee, 2, '10'), (cls.latte, 1, '15'), (cls.coffee, 3, '10')):
            total = D(price) * qty
            order = Order.objects.create(user=cls.user, customer=cls.customer, total_amount=total,
                                         subtotal_amount=total, received_amount=total, warehouse=branch)
            OrderItem.objects.create(order=order, product=product, quantity=D(qty), price=D(price),
                                     cost_price=product.cost_price)
            StockTransaction.objects.create(product=product, transaction_type='OUT', quantity=D(qty),
                                            unit_price=D(price), reference_number=str(order.id))
        first, last = Order.objects.order_by('id').first(), Order.objects.order_by('id').last()
        Order.objects.filter(pk=first.pk).update(vat_rate_snapshot=D('14'), vat_included_snapshot=True)
        Order.objects.filter(pk=last.pk).update(vat_rate_snapshot=D('14'), vat_included_snapshot=False,
                                                vat_amount=D('5.25'))

    def setUp(self):
        self.client.force_login(self.user)

    def test_profit_and_tax_match_line_by_line(self):
        lines = OrderItem.objects.all()
        rows, totals = profitability()
        self.assertEqual(totals['revenue'], sum((it.subtotal for it in lines), D('0')))
        self.assertEqual(totals['cogs'], sum((it.cogs for it in lines), D('0')))
        by_name = {r['name']: r for r in rows}
        self.assertEqual(by_name['Coffee']['qty'], D('5'))
        by_cat = {r['name']: r for r in profitability(group='category')[0]}
        self.assertEqual(by_cat['Drinks']['qty'], D('6'))
        top = {r['name']: r['profit'] for r in sales_analytics()['top_profit']}
        self.assertEqual(top['Latte'], sum((it.gross_profit for it in lines if it.product.name == 'Latte'), D('0')))
        orders = Order.objects.active()
        self.assertEqual(orders_vat_total(orders),
                         sum(((o.vat_breakdown() or {}).get('tax') or D('0') for o in orders), D('0')))
        self.assertEqual(orders_vat_total(orders, included_only=True),
                         sum((vb['tax'] for vb in (o.vat_breakdown() for o in orders) if vb and vb['included']), D('0')))
        self.assertGreater(orders_vat_total(orders), D('5.25'))

    def test_long_reports_show_latest_rows_with_full_totals(self):
        out = StockTransaction.objects.filter(transaction_type='OUT')
        r = self.client.get(reverse('sold_items_report'))
        self.assertEqual(r.context['total_quantity'], sum((t.quantity for t in out), D('0')))
        self.assertEqual(r.context['total_revenue'], sum((t.total_price for t in out), D('0')))
        self.assertFalse(r.context['rows_cut'])
        r = self.client.get(reverse('order_report'))
        self.assertEqual(r.context['count'], 3)
        self.assertEqual(r.context['total_amount'], D('65'))
        self.assertEqual(r.context['total_collected'], D('65'))
        self.assertFalse(r.context['rows_cut'])

    def test_restaurant_reports_add_up(self):
        r = self.client.get(reverse('restaurant:category_sales_report') + '?period=all')
        rows = {row['category'].name: row for row in r.context['rows']}
        self.assertEqual(rows['Drinks']['revenue'], D('65.00'))
        self.assertEqual(rows['Drinks']['quantity'], D('6'))
        r = self.client.get(reverse('restaurant:product_sales_report') + '?period=all')
        got = {row['product'].name: row for c in r.context['categories'] for row in c['rows']}
        self.assertEqual(got['Coffee']['quantity'], D('5'))
        self.assertEqual(got['Coffee']['revenue'], D('50.00'))
        self.assertEqual(got['Latte']['revenue'], D('15.00'))

#!/usr/bin/env python3
import sqlite3
from pathlib import Path
import tkinter as tk
from tkinter import ttk, messagebox

ROOT = Path(__file__).resolve().parent
DB_PATH = ROOT / 'brightmart.db'


def get_connection() -> sqlite3.Connection:
	conn = sqlite3.connect(DB_PATH)
	conn.execute('PRAGMA foreign_keys = ON;')
	return conn


class BrightMartApp(tk.Tk):
	def __init__(self) -> None:
		super().__init__()
		self.title('BrightMart Admin')
		self.geometry('900x600')

		nb = ttk.Notebook(self)
		nb.pack(fill=tk.BOTH, expand=True)

		self.customers_tab = CustomersTab(nb)
		nb.add(self.customers_tab, text='Customers')

		self.products_tab = ProductsTab(nb)
		nb.add(self.products_tab, text='Products')


class CustomersTab(ttk.Frame):
	def __init__(self, parent) -> None:
		super().__init__(parent)

		# Form
		form = ttk.Frame(self)
		form.pack(side=tk.TOP, fill=tk.X, padx=8, pady=8)

		self.first_name = tk.StringVar()
		self.last_name = tk.StringVar()
		self.email = tk.StringVar()
		self.phone = tk.StringVar()
		self.status = tk.StringVar(value='active')

		for idx, (label, var) in enumerate([
			('First Name', self.first_name),
			('Last Name', self.last_name),
			('Email', self.email),
			('Phone', self.phone),
			('Status', self.status),
		]):
			lbl = ttk.Label(form, text=label)
			lbl.grid(row=0, column=idx*2, sticky=tk.W, padx=4)
			ent = ttk.Entry(form, textvariable=var, width=20)
			ent.grid(row=0, column=idx*2+1, sticky=tk.W, padx=4)

		btns = ttk.Frame(self)
		btns.pack(side=tk.TOP, fill=tk.X, padx=8)
		self.add_btn = ttk.Button(btns, text='Add', command=self.add_customer)
		self.add_btn.pack(side=tk.LEFT, padx=4)
		self.update_btn = ttk.Button(btns, text='Update', command=self.update_customer)
		self.update_btn.pack(side=tk.LEFT, padx=4)
		self.delete_btn = ttk.Button(btns, text='Delete', command=self.delete_customer)
		self.delete_btn.pack(side=tk.LEFT, padx=4)
		self.refresh_btn = ttk.Button(btns, text='Refresh', command=self.refresh)
		self.refresh_btn.pack(side=tk.LEFT, padx=4)

		# Table
		self.tree = ttk.Treeview(self, columns=(
			'id', 'first_name', 'last_name', 'email', 'phone', 'status'
		), show='headings', height=12)
		for col, text in [
			('id', 'ID'), ('first_name', 'First'), ('last_name', 'Last'), ('email', 'Email'),
			('phone', 'Phone'), ('status', 'Status')
		]:
			self.tree.heading(col, text=text)
			self.tree.column(col, width=140 if col != 'id' else 60)
		self.tree.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)
		self.tree.bind('<<TreeviewSelect>>', self.on_select)

		self.refresh()

	def refresh(self) -> None:
		for row in self.tree.get_children():
			self.tree.delete(row)
		with get_connection() as conn:
			rows = conn.execute(
				"SELECT customer_id, first_name, last_name, email, phone, status FROM customers ORDER BY customer_id"
			).fetchall()
		for r in rows:
			self.tree.insert('', tk.END, values=r)

	def on_select(self, _event=None) -> None:
		item = self.tree.selection()
		if not item:
			return
		values = self.tree.item(item[0], 'values')
		_, first, last, email, phone, status = values
		self.first_name.set(first)
		self.last_name.set(last)
		self.email.set(email)
		self.phone.set(phone)
		self.status.set(status)

	def add_customer(self) -> None:
		try:
			with get_connection() as conn:
				conn.execute(
					"INSERT INTO customers (first_name, last_name, email, phone, status) VALUES (?,?,?,?,?)",
					(self.first_name.get().strip(), self.last_name.get().strip(), self.email.get().strip(), self.phone.get().strip(), self.status.get().strip() or 'active')
				)
			self.refresh()
		except sqlite3.IntegrityError as e:
			messagebox.showerror('Error', f'Integrity error: {e}')

	def update_customer(self) -> None:
		item = self.tree.selection()
		if not item:
			messagebox.showinfo('Select', 'Select a customer to update')
			return
		cid = self.tree.item(item[0], 'values')[0]
		try:
			with get_connection() as conn:
				conn.execute(
					"UPDATE customers SET first_name=?, last_name=?, phone=?, status=? WHERE customer_id=?",
					(self.first_name.get().strip(), self.last_name.get().strip(), self.phone.get().strip(), self.status.get().strip() or 'active', cid)
				)
			self.refresh()
		except sqlite3.IntegrityError as e:
			messagebox.showerror('Error', f'Integrity error: {e}')

	def delete_customer(self) -> None:
		item = self.tree.selection()
		if not item:
			messagebox.showinfo('Select', 'Select a customer to delete')
			return
		cid = self.tree.item(item[0], 'values')[0]
		if not messagebox.askyesno('Confirm', f'Delete customer #{cid}?'):
			return
		with get_connection() as conn:
			conn.execute("DELETE FROM customers WHERE customer_id=?", (cid,))
		self.refresh()


class ProductsTab(ttk.Frame):
	def __init__(self, parent) -> None:
		super().__init__(parent)

		form = ttk.Frame(self)
		form.pack(side=tk.TOP, fill=tk.X, padx=8, pady=8)

		self.name = tk.StringVar()
		self.sku = tk.StringVar()
		self.category = tk.StringVar()
		self.price = tk.StringVar()
		self.stock = tk.StringVar()
		self.supplier_id = tk.StringVar()

		for idx, (label, var, width) in enumerate([
			('Name', self.name, 24),
			('SKU', self.sku, 14),
			('Category', self.category, 14),
			('Price', self.price, 10),
			('Stock', self.stock, 8),
			('Supplier ID', self.supplier_id, 10),
		]):
			lbl = ttk.Label(form, text=label)
			lbl.grid(row=0, column=idx*2, sticky=tk.W, padx=4)
			ent = ttk.Entry(form, textvariable=var, width=width)
			ent.grid(row=0, column=idx*2+1, sticky=tk.W, padx=4)

		btns = ttk.Frame(self)
		btns.pack(side=tk.TOP, fill=tk.X, padx=8)
		self.add_btn = ttk.Button(btns, text='Add', command=self.add_product)
		self.add_btn.pack(side=tk.LEFT, padx=4)
		self.update_btn = ttk.Button(btns, text='Update', command=self.update_product)
		self.update_btn.pack(side=tk.LEFT, padx=4)
		self.delete_btn = ttk.Button(btns, text='Delete', command=self.delete_product)
		self.delete_btn.pack(side=tk.LEFT, padx=4)
		self.refresh_btn = ttk.Button(btns, text='Refresh', command=self.refresh)
		self.refresh_btn.pack(side=tk.LEFT, padx=4)

		self.tree = ttk.Treeview(self, columns=(
			'id', 'name', 'sku', 'category', 'unit_price', 'stock_quantity', 'supplier_id'
		), show='headings', height=12)
		for col, text, width in [
			('id', 'ID', 60), ('name', 'Name', 180), ('sku', 'SKU', 120), ('category', 'Category', 120),
			('unit_price', 'Price', 80), ('stock_quantity', 'Stock', 80), ('supplier_id', 'Supplier', 80)
		]:
			self.tree.heading(col, text=text)
			self.tree.column(col, width=width)
		self.tree.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)
		self.tree.bind('<<TreeviewSelect>>', self.on_select)

		self.refresh()

	def refresh(self) -> None:
		for row in self.tree.get_children():
			self.tree.delete(row)
		with get_connection() as conn:
			rows = conn.execute(
				"SELECT product_id, name, sku, category, unit_price, stock_quantity, supplier_id FROM products ORDER BY product_id"
			).fetchall()
		for r in rows:
			self.tree.insert('', tk.END, values=r)

	def on_select(self, _event=None) -> None:
		item = self.tree.selection()
		if not item:
			return
		values = self.tree.item(item[0], 'values')
		_, name, sku, category, price, stock, supplier_id = values
		self.name.set(name)
		self.sku.set(sku)
		self.category.set(category)
		self.price.set(str(price))
		self.stock.set(str(stock))
		self.supplier_id.set(str(supplier_id))

	def add_product(self) -> None:
		try:
			price = float(self.price.get()) if self.price.get() else 0.0
			stock = int(self.stock.get()) if self.stock.get() else 0
			supplier_id = int(self.supplier_id.get())
			with get_connection() as conn:
				conn.execute(
					"INSERT INTO products (supplier_id, name, sku, category, unit_price, stock_quantity) VALUES (?,?,?,?,?,?)",
					(supplier_id, self.name.get().strip(), self.sku.get().strip(), self.category.get().strip(), price, stock)
				)
			self.refresh()
		except ValueError:
			messagebox.showerror('Error', 'Price, Stock, and Supplier ID must be numeric')
		except sqlite3.IntegrityError as e:
			messagebox.showerror('Error', f'Integrity error: {e}')

	def update_product(self) -> None:
		item = self.tree.selection()
		if not item:
			messagebox.showinfo('Select', 'Select a product to update')
			return
		pid = self.tree.item(item[0], 'values')[0]
		try:
			price = float(self.price.get()) if self.price.get() else 0.0
			stock = int(self.stock.get()) if self.stock.get() else 0
			supplier_id = int(self.supplier_id.get())
			with get_connection() as conn:
				conn.execute(
					"UPDATE products SET name=?, category=?, unit_price=?, stock_quantity=?, supplier_id=? WHERE product_id=?",
					(self.name.get().strip(), self.category.get().strip(), price, stock, supplier_id, pid)
				)
			self.refresh()
		except ValueError:
			messagebox.showerror('Error', 'Price, Stock, and Supplier ID must be numeric')
		except sqlite3.IntegrityError as e:
			messagebox.showerror('Error', f'Integrity error: {e}')

	def delete_product(self) -> None:
		item = self.tree.selection()
		if not item:
			messagebox.showinfo('Select', 'Select a product to delete')
			return
		pid = self.tree.item(item[0], 'values')[0]
		if not messagebox.askyesno('Confirm', f'Delete product #{pid}?'):
			return
		with get_connection() as conn:
			conn.execute("DELETE FROM products WHERE product_id=?", (pid,))
		self.refresh()


if __name__ == '__main__':
	if not DB_PATH.exists():
		messagebox.showinfo('Info', 'Database not found. Creating and seeding now...')
		import subprocess, sys
		subprocess.run([sys.executable, str(ROOT / 'setup_db.py')], check=True)
	app = BrightMartApp()
	app.mainloop()
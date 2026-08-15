#!/usr/bin/python3
"""Display product data from JSON, CSV, or SQLite."""

import csv
import json
import sqlite3
from flask import Flask, render_template, request


app = Flask(__name__)


def read_json_file():
    """Read product data from JSON."""
    try:
        with open('products.json', 'r', encoding='utf-8') as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def read_csv_file():
    """Read product data from CSV."""
    products = []

    try:
        with open('products.csv', 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)

            for row in reader:
                row['id'] = int(row['id'])
                row['price'] = float(row['price'])
                products.append(row)

    except FileNotFoundError:
        return []

    return products


def read_sql_file():
    """Read product data from SQLite."""
    try:
        conn = sqlite3.connect('products.db')
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        cursor.execute(
            'SELECT id, name, category, price FROM Products'
        )

        rows = cursor.fetchall()
        conn.close()

        return [dict(row) for row in rows]

    except sqlite3.Error:
        return None


@app.route('/products')
def products():
    """Display products according to requested source."""
    source = request.args.get('source')
    product_id = request.args.get('id')

    if source == 'json':
        products_list = read_json_file()

    elif source == 'csv':
        products_list = read_csv_file()

    elif source == 'sql':
        products_list = read_sql_file()

        if products_list is None:
            return render_template(
                'product_display.html',
                products=[],
                error='Database error'
            )

    else:
        return render_template(
            'product_display.html',
            products=[],
            error='Wrong source'
        )

    if product_id:
        try:
            product_id = int(product_id)
        except ValueError:
            return render_template(
                'product_display.html',
                products=[],
                error='Product not found'
            )

        products_list = [
            product
            for product in products_list
            if int(product['id']) == product_id
        ]

        if not products_list:
            return render_template(
                'product_display.html',
                products=[],
                error='Product not found'
            )

    return render_template(
        'product_display.html',
        products=products_list,
        error=None
    )


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

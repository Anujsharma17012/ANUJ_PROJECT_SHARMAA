import pandas as pd
import ast

from sympy import product

products = pd.read_csv("data/product_inventory.csv")

products["sizes_available"] = products["sizes_available"].apply(lambda x: x.split("|"))

products["stock_per_size"] = products["stock_per_size"].apply(lambda x: ast.literal_eval(x))

products["tags"] = products["tags"].apply(lambda x: x.split(","))

def get_product(product_id):
    product = products[products["product_id"]==product_id]
    if product.empty:
        return None
    
    return product.to_dict(orient="records")[0]

def search_products(
        max_price=None, size=None, tags=None , prioritize_sale=False
):
    filtered_products = products.copy()
    if max_price is not None:
        filtered_products = filtered_products[filtered_products["price"] <= max_price]

        if size is not None:
            filtered_products = filtered_products[filtered_products["sizes_available"].apply(lambda sizes: str(size) in sizes)]

        if size is not None:
            filtered_products = filtered_products[filtered_products["stock_per_size"].apply(lambda stock: stock.get(str(size), 0) > 0)]

        if tags :
            filtered_products = filtered_products[filtered_products["tags"].apply(lambda product_tags : any(
                tag.lower() in [t.lower() for t in product_tags]
                for tag in tags
            )
            if isinstance(product_tags, list)
            else False          
            )]

        if prioritize_sale:
            filtered_products = filtered_products.sort_values(by=["is_sale", "bestseller_score"], ascending=[False, False])
        else:
            filtered_products = filtered_products.sort_values(by="bestseller_score", ascending=False)
              
            return filtered_products.head(3).to_dict(orient="records")
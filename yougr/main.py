from request import *
from lxml import html
import json
import math
from db import *
from urllib.parse import urljoin
import gzip
import hashlib

create_database()
create_category_table()

def add_page_save(page, page_name):
    folder_path = "C:/Users/manan.prajapati/Desktop/Practice/all_page_save/yougr/product_paggination"

    file_path = f"{folder_path}/{page_name}.html.gz"

    with open(file_path, "wt",encoding='utf-8') as f:
        f.write(page)

base_url="https://www.you.gr/"

url="https://www.you.gr/moda/andriki-endysi-ypodisi/andrika-t-shirt?pg=1"

data=request(url)

tree=html.fromstring(data)

total_products=int(tree.xpath("//li[@data-fname='Sex']//span[@class='qt']/text()")[0])
print(total_products)

product_per_page=20
total_pages=math.ceil(total_products/product_per_page)
print(total_pages)

for page in range(1, total_pages + 1):
    dynamic_url=f"https://www.you.gr/moda/andriki-endysi-ypodisi/andrika-t-shirt?pg={page}"
    
    print(dynamic_url)
    url_data=request(dynamic_url)
    url_tree=html.fromstring(url_data)
    hash_value = hashlib.md5(dynamic_url.encode()).hexdigest()
    add_page_save(url_data,hash_value)


    category_url=url_tree.xpath("string(//link[@id='canonical-tag']/@href)")
    
    product_url=url_tree.xpath("//div[@class='topSide']/h2/a/@href")
    for i in product_url:
        final_url=urljoin(base_url,i)
        output={
            'category_url':category_url,
            'product_url':final_url
        }
        insert_product_url(output)
            

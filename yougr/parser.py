from db import *
from request import *
from lxml import html
from urllib.parse import urljoin
import json
from concurrent.futures import ThreadPoolExecutor
import hashlib
import gzip
import re

base_url = "https://www.you.gr/"
product_urls = [row[0] for row in fetch_product_url()]
print(len(product_urls))

create_product_details_table()

def add_page_save(page, page_name):
    folder_path = "C:/Users/manan.prajapati/Desktop/Practice/all_page_save/yougr/product_page"
    file_path = f"{folder_path}/{page_name}.html.gz"
    with gzip.open(file_path, "wt", encoding='utf-8') as f:
        f.write(page)

def parser(url):
    try:
        data = request(url)
        hash_value = hashlib.md5(url.encode()).hexdigest()
        tree = html.fromstring(data)

        _name = tree.xpath("//meta[@property='og:title']/@content")
        raw_name = _name[0].strip() if _name else "N/A"

        product_name = raw_name.split('|')[0].strip() if '|' in raw_name else raw_name

        sku = tree.xpath("string(//span[@class='itemCode elem_block']/@data-skunumber)").strip() or "N/A"
        raw = tree.xpath("string(//div[@class='final-price']/text())").strip() or "N/A"
        match = re.match(r"([\d.,]+)\s*([^\d.,]+)", raw)
        if match:
            price = match.group(1)       
            currency = match.group(2).strip() 
        else:
            price, currency = "N/A", "N/A"

        if price !="N/A":
            add_page_save(data, hash_value)
            color = tree.xpath("//div[@class='option btnFakeRadio XrwmatologioColor']/a/@href")
            color_variants = [urljoin(base_url, c) for c in color] or "N/A"

            instock_size = tree.xpath("""
                //div[
                    contains(@class, 'btnFakeRadio') and
                    contains(@class, 'XrwmatologioSize') and
                    not(contains(@class, 'NoStock'))
                ]/span[@class='value']/text()
            """)
            outofstock_size = tree.xpath("""
                //div[
                    contains(@class, 'btnFakeRadio') and
                    contains(@class, 'XrwmatologioSize') and
                    contains(@class, 'NoStock')
                ]/span[@class='value']/text()
            """)
            size = {
                'In-Stock': instock_size if instock_size else "N/A",
                'Out-Of-Stock': outofstock_size if outofstock_size else "N/A"
            }

            img = tree.xpath("//a[@class='photoGalleryItem']/@href")
            images = list(dict.fromkeys(img)) or "N/A"

            details = []
            for row in tree.xpath("//div[@class='topSpecsSection']//li[not(@style='display:none')]"):
                key = row.xpath("span[1]/text()")
                value = row.xpath("span[2]/a/text() | span[2]/text()")
                if key and value:
                    details.append({
                        "key": key[0].strip().rstrip(":"),
                        "value": value[0].strip()
                    })
            if not details:
                details = "N/A"

            desc_items = tree.xpath("//div[@class='product-dynamic-content']//li/text()")

            if desc_items:
                description = [item.strip() for item in desc_items if item.strip()]
            else:
                # Try <br/> separated text
                desc_items = tree.xpath("//div[@class='product-dynamic-content']//p//text() | //div[@class='product-dynamic-content']//br/following-sibling::text()")
                description = [item.strip().lstrip('-').strip() for item in desc_items if item.strip()]

            if not description:
                # Plain text with newlines
                raw_text = tree.xpath("string(//div[@class='product-dynamic-content'])")
                description = [line.strip() for line in raw_text.splitlines() if line.strip()]

            description = description or "N/A"

            tech_specs = []
            for section in tree.xpath("//div[@class='techSection open']"):
                section_title = section.xpath(".//a[@class='techTitle']/span[2]/text()")
                if not section_title:
                    continue
                section_data = {
                    "key": section_title[0].strip(),
                    "value": []
                }
                rows = section.xpath(".//div[@class='techRows']/div[contains(@class,'row') and not(@style='display:none')]")
                for row in rows:
                    key = row.xpath(".//div[contains(@class,'techLabel')]/span/text()")
                    value = row.xpath(".//div[contains(@class,'prodFeature')]/span/text()")
                    if key and value and value[0].strip():
                        section_data["value"].append({
                            "key": key[0].strip(),
                            "value": value[0].strip()
                        })
                tech_specs.append(section_data)
            if not tech_specs:
                tech_specs = "N/A"

            output = {
                'product_url': url,
                'product_name': product_name,
                'sku': sku,
                'price': price,
                'currency':currency,
                'images': images,
                'color_variants': color_variants,
                'sizes': size,
                'details': details,
                'description': description,
                'features': tech_specs
            }

            insert_product_details(output)
            update_status(url)
            print(f"✅ Done: {output['sku']} — {output['product_name']}")

    except Exception as e:
        print(f"❌ Failed for {url}: {e}")

with ThreadPoolExecutor(max_workers=5) as f:
    f.map(parser, product_urls)
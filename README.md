# Shopify Scraper API for Python

Get the products and collections of any Shopify store as JSON with the [Shopify Scraper API](https://hasdata.com/apis/shopify-api?utm_source=github&utm_medium=syndication&utm_campaign=shopify-api-python) from HasData. You only need the address of the store.

[Get an API key](https://app.hasdata.com/sign-up?utm_source=github&utm_medium=syndication&utm_campaign=shopify-api-python) | [API documentation](https://docs.hasdata.com/apis/shopify/products?utm_source=github&utm_medium=syndication&utm_campaign=shopify-api-python)

## Install

```bash
pip install shopify-python-api
```

## Quick start

```python
from shopify_api import ShopifyAPI

client = ShopifyAPI("YOUR_API_KEY")

result = client.products({
    "url": "https://b2bdemoexperience.myshopify.com",
    "limit": 10,
})

for product in result["products"]:
    print(product["title"], product["variants"][0]["price"])
```

## Methods and parameters

| Method | What it does |
| --- | --- |
| `products(params)` | Returns products with variants, prices, SKUs, options and images |
| `collections(params)` | Returns collections with their handles and product counts |

Get the collections of a store:

```python
result = client.collections({"url": "https://b2bdemoexperience.myshopify.com"})

for collection in result["collections"]:
    print(collection["handle"], collection["products_count"])
```

Parameters:

| Parameter | What it does |
| --- | --- |
| `url` | Required. Address of the store |
| `limit` | Items per page, from 1 to 250 |
| `page` | Page number, starting from 1 |
| `collection` | Only for `products`. Collection handle, to get the products of one collection |

All parameters are in the documentation: [products](https://docs.hasdata.com/apis/shopify/products?utm_source=github&utm_medium=syndication&utm_campaign=shopify-api-python) and [collections](https://docs.hasdata.com/apis/shopify/collections?utm_source=github&utm_medium=syndication&utm_campaign=shopify-api-python).

## Response

Shortened:

```json
{
  "requestMetadata": {"id": "4acfe3fe-d0a1-44eb-911f-7a10283c7339", "status": "ok"},
  "products": [
    {
      "id": 9748712456514,
      "title": "Basket Weave Wool Rug",
      "handle": "basket-weave-wool-rug",
      "vendor": "Parachute Home",
      "product_type": "Rugs & Pads",
      "variants": [
        {
          "id": 49864646066498,
          "title": "5x8",
          "sku": "RUGBKTCRM5X8",
          "price": "649.00",
          "compare_at_price": null,
          "available": true
        }
      ],
      "images": [{"id": 47200952385858, "width": 1919, "height": 2400}],
      "options": [{"name": "Size", "values": ["5x8", "3x5", "8x10"]}]
    }
  ]
}
```

## Errors

The client raises `ValueError` with the reason:

- **401**: the API key is wrong.
- **422**: a parameter is missing or invalid. The exception also has `validation_errors`, a list with each field and the rule it broke.
- **429**: too many requests at the same time for your plan. Wait for a running request to finish, then try again.

```python
try:
    client.products({"limit": 10})
except ValueError as error:
    print(error)
    print(getattr(error, "validation_errors", None))
```

Network problems raise the usual `requests` exceptions. A request waits up to 300 seconds. To change that, pass `timeout` to the constructor.

## Free plan

The free plan includes 1,000 credits every month, no credit card required. See [plans and pricing](https://hasdata.com/prices?utm_source=github&utm_medium=syndication&utm_campaign=shopify-api-python).

## License

MIT

HasData is an independent service and is not affiliated with, endorsed by, or sponsored by Shopify Inc. Shopify is a trademark of its respective owner.

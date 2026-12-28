import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from unittest import mock
from urllib.parse import parse_qsl, urlsplit

from shopify_api import ShopifyAPI


class ClientTest(unittest.TestCase):
    def setUp(self):
        test = self
        test.reply = (200, json.dumps({'requestMetadata': {'status': 'ok'}}))

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                test.query = parse_qsl(urlsplit(self.path).query)
                status, body = test.reply
                self.send_response(status)
                self.end_headers()
                self.wfile.write(body.encode())

            def log_message(self, *args):
                pass

        server = HTTPServer(('127.0.0.1', 0), Handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)

        url = f'http://127.0.0.1:{server.server_port}/'
        for name in ('SHOPIFY_COLLECTIONS_API', 'SHOPIFY_PRODUCTS_API'):
            patcher = mock.patch(f'shopify_api.client.{name}', url)
            patcher.start()
            self.addCleanup(patcher.stop)

        self.client = ShopifyAPI('key')

    def test_products_sends_the_store_and_the_page(self):
        self.client.products({'url': 'https://shop.example', 'page': 2})

        self.assertEqual(self.query, [('url', 'https://shop.example'), ('page', '2'), ('source', 'python_sdk')])

    def test_validation_error_names_the_field(self):
        errors = [{'rule': 'required', 'field': 'url', 'message': 'required validation failed'}]
        self.reply = (422, json.dumps({'errors': errors}))

        with self.assertRaisesRegex(ValueError, 'url: required validation failed') as caught:
            self.client.collections({})

        self.assertEqual(caught.exception.validation_errors, errors)

    def test_html_error_page_raises_value_error_with_status(self):
        self.reply = (502, '<html>Bad Gateway</html>')

        with self.assertRaisesRegex(ValueError, 'HTTP 502'):
            self.client.collections({'url': 'https://shop.example'})

    def test_failed_scrape_keeps_the_reason_from_the_api(self):
        self.reply = (400, json.dumps({'requestMetadata': {'status': 'error'}, 'errorMessage': 'Page not found'}))

        with self.assertRaisesRegex(ValueError, 'Page not found'):
            self.client.collections({})


if __name__ == '__main__':
    unittest.main()

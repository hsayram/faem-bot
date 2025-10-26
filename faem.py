import os
import json
import urllib
import requests

FAEM_JWT = os.environ['FAEM_JWT']

def get_address(name_to_find):
    url = "https://crm.apis.stage.faem.pro/api/v2/addresses/levenshtein"
    data = json.dumps({"name" : name_to_find}).encode("utf-8")
    headers = {"content-type": "application/json"}
    request = urllib.request.Request(
        url=url,
        data=data,
        headers=headers)
    response = json.loads(
        urllib.request.urlopen(request).read().decode("utf-8"))
    return response[0]


def get_services():
    url = "https://client.apis.stage.faem.pro/api/v2/options"
    response = json.loads(requests.get(url=url).content.decode("utf-8"))
    services = response["services"]
    return services


def get_service_uuid(service_name):
    services = get_services()
    service = next((service for service in services if service["name"] == service_name), None)
    service_uuid = service["uuid"]
    return service_uuid


def get_tariff(departure_address, arrival_address, service_uuid):
    url = "https://crm.apis.stage.faem.pro/api/v2/orders/tariff"
    data = json.dumps({
        "routes" : [departure_address, arrival_address],
        "service_uuid" : service_uuid}).encode("utf-8")
    headers = {"content-type": "application/json"}
    request = urllib.request.Request(
        url=url,
        data=data,
        headers=headers)
    response = json.loads(urllib.request.urlopen(request).read().decode("utf-8"))
    return response


def get_order(order_uuid):
    url = f"https://crm.apis.stage.faem.pro/api/v2/orders/{order_uuid}"
    headers = {"content-type": "application/json"}
    request = urllib.request.Request(
        url=url,
        headers=headers)
    response = json.loads(urllib.request.urlopen(request).read().decode("utf-8"))
    return response


def add_client(phone_number, chat_id):
    url = "https://client.apis.stage.faem.pro/api/v2/settelegramid"
    data = json.dumps({
        "phone" : str(phone_number),
        "telegram_id": str(chat_id)}).encode("utf-8")
    headers = {"content-type": "application/json"}
    request = requests.post(
        url=url,
        data=data,
        headers=headers)


def get_client_phone_number(chat_id):
    url = f"https://client.apis.stage.faem.pro/api/v2/gettelegramid/{str(chat_id)}"
    response = json.loads(
        requests.get(url=url).content.decode("utf-8"))
    return response


def create_order(departure_address, arrival_address, service_uuid, phone):
    url = "https://client.apis.stage.faem.pro/api/v2/orders"
    headers = {
        "Source" : "ios_client_app_1",
        "content-type": "application/json",
        "Authorization" : f"Bearer {FAEM_JWT}"
    }
    data = json.dumps({
        "callback_phone" : phone,
        "routes" : [departure_address, arrival_address],
        "service_uuid" : service_uuid
    })
    request = requests.post(url=url, data=data, headers=headers)

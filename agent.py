import os
import json
import apiai

CLIENT_ACCESS_TOKEN = os.environ['CLIENT_ACCESS_TOKEN']

def request(text, chat_id):
    request = apiai.ApiAI(CLIENT_ACCESS_TOKEN).text_request()
    request.lang = "ru"
    request.session_id = str(chat_id)
    request.query = text
    response = json.loads(request.getresponse().read().decode("utf-8"))
    print(response)
    return response


def get_intent_name(response):
    intent_name = response["result"]["metadata"]["intentName"]
    return intent_name


def get_order_context_parameters(response):
    contexts = response["result"]["contexts"]
    order_context = next((context for context in contexts if context["name"] == "order"), None)
    parameters = order_context["parameters"]
    return parameters


def get_reply_text(response):
    reply_text = response["result"]["fulfillment"]["speech"]
    return reply_text


def get_departure_address(order_context_parameters):
    street = order_context_parameters["departure-address-street"]
    house = str(int(order_context_parameters["departure-address-house"]))
    letter = order_context_parameters["departure-address-letter"]
    building = order_context_parameters["departure-address-building"]

    if building != '':
        building = f'/{str(int(building))}'

    departure_address = f'{street} {house}{letter}{building}'

    return departure_address


def get_arrival_address(order_context_parameters):
    street = order_context_parameters["arrival-address-street"]
    house = str(int(order_context_parameters["arrival-address-house"]))
    letter = order_context_parameters["arrival-address-letter"]
    building = order_context_parameters["arrival-address-building"]

    if building != '':
        building = f'/{str(int(building))}'

    arrival_address = f'{street} {house}{letter}{building}'

    return arrival_address


def get_service(order_context_parameters):
    service = order_context_parameters['service']
    return service

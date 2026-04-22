import configuration
import data
import requests

def post_create_order(order_body):
    return requests.post(
        configuration.SERVICE_BASE_URL + configuration.CREATE_ORDER_PATH,
        json=order_body,
        headers=data.headers,
    )

def get_order_by_track(track):
    return requests.get(
        configuration.SERVICE_BASE_URL + configuration.GET_ORDER_BY_TRACK_PATH,
        params={"t": track},
    )

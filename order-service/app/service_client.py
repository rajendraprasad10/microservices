import requests

USER_SERVICE = "http://user-service:8001"
PRODUCT_SERVICE = "http://product-service:8002"
NOTIFICATION_SERVICE = "http://notification-service:8004"


def get_user(user_id):
    response = requests.get(
        f"{USER_SERVICE}/users/{user_id}"
    )

    return response.json()


def get_product(product_id):
    response = requests.get(
        f"{PRODUCT_SERVICE}/products/{product_id}"
    )

    return response.json()


def send_notification(message):
    response = requests.post(
        f"{NOTIFICATION_SERVICE}/notify",
        json={"message": message}
    )

    return response.json()

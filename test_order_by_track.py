# Алина Лемешевская, 42-я когорта — Финальный проект. Инженер по тестированию плюс
import data
import sender_stand_request

def test_create_order_and_get_by_track_returns_200():
    create_response = sender_stand_request.post_create_order(data.order_body)
    create_response.raise_for_status()

    track = create_response.json().get("track")
    assert track is not None, "В ответе на создание заказа нет поля 'track'"

    get_response = sender_stand_request.get_order_by_track(track)
    assert get_response.status_code == 200


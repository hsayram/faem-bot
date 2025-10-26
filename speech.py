import os
import json
import urllib
import requests

YANDEX_PASSPORT_OAUTH_TOKEN = os.environ['YANDEX_PASSPORT_OAUTH_TOKEN']
YANDEX_CLOUD_FOLDER_ID = os.environ['YANDEX_CLOUD_FOLDER_ID']

def get_iam_token():
    url = "https://iam.api.cloud.yandex.net/iam/v1/tokens"
    data = json.dumps({
        "yandexPassportOauthToken" : YANDEX_PASSPORT_OAUTH_TOKEN}).encode("utf-8")
    headers = {
        "content-type": "application/json"
    }
    request = urllib.request.Request(
        url=url,
        data=data,
        headers=headers)
    response = json.loads(
        urllib.request.urlopen(request).read().decode("utf-8"))
    return response["iamToken"]

def stt(audio_url):
    iam_token = get_iam_token()

    params = "&".join([
        "topic=maps",
        "folderId=%s" % YANDEX_CLOUD_FOLDER_ID,
        "lang=ru-RU"])
    url = "https://stt.api.cloud.yandex.net/speech/v1/stt:recognize?%s" % params
    data = urllib.request.urlopen(audio_url).read()
    headers = {
        "Authorization" : "Bearer %s" % iam_token}
    request = urllib.request.Request(
        url=url,
        data=data,
        headers=headers)
    response = json.loads(
        urllib.request.urlopen(request).read().decode("utf-8"))

    if response.get("error_code") is None:
        return response.get("result")

    error_message = "Не удалось распознать голосовое сообщение."
    return error_message

def tts(text):
    """
    Пример вызова функции и записи результата в файл:
    resp = "Тестовое сообщение"
    with open('c:/users/hsayr/fatima/telegram/speech.ogg', 'wb') as f:
        for audio_content in tts(resp):
            f.write(audio_content)

    """

    url = "https://tts.api.cloud.yandex.net/speech/v1/tts:synthesize"
    data = {
        "text": text,
        "lang": "ru-RU",
        "voice" : "alyss",
        "emotion" : "good",
        "folderId": YANDEX_CLOUD_FOLDER_ID}
    headers = {
        "Authorization": "Bearer " + get_iam_token()}

    with requests.post(
            url=url,
            headers=headers,
            data=data,
            stream=True
    ) as resp:
        if resp.status_code != 200:
            raise RuntimeError(
                "Invalid response received: code: {}, message: {}".format(
                    resp.status_code,
                    resp.text))
        for chunk in resp.iter_content(chunk_size=None):
            yield chunk

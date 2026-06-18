import allure
import json


class AllureHelper:

    @staticmethod
    def attach_request(url, payload=None):

        allure.attach(
            url,
            name="Request URL",
            attachment_type=allure.attachment_type.TEXT
        )

        if payload:
            allure.attach(
                json.dumps(payload, indent=4),
                name="Request Payload",
                attachment_type=allure.attachment_type.JSON
            )

    @staticmethod
    def attach_response(response):
        allure.attach(
            str(response.status_code),
            name="Status Code",
            attachment_type=allure.attachment_type.TEXT
        )

        allure.attach(
            response.text,
            name="Response Body",
            attachment_type=allure.attachment_type.JSON
        )
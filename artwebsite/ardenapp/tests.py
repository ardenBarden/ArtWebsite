from django.test import TestCase
from django.test import override_settings
from django.urls import reverse
from unittest.mock import patch


class ContactFormWorkflowTests(TestCase):
    def test_homepage_renders_captcha_inputs(self):
        response = self.client.get(reverse('homepage'))

        self.assertContains(response, 'name="captcha_0"')
        self.assertContains(response, 'name="captcha_1"')

    @override_settings(
        EMAIL_HOST_USER='artist@example.test',
        DEFAULT_FROM_EMAIL='sender@example.test',
        CONTACT_EMAIL='artist@example.test',
    )
    def test_valid_submission_sends_email_and_returns_success(self):
        with patch('ardenapp.views.ContactForm') as contact_form_class:
            with patch('ardenapp.views.send_mail') as send_mail_mock:
                form = contact_form_class.return_value
                form.is_valid.return_value = True
                form.cleaned_data = {
                    'name': 'Visitor',
                    'email': 'visitor@example.test',
                    'message': 'Hello!',
                    'captcha': 'answer',
                }

                response = self.client.post(reverse('contact_submit'), {})

        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {'status': 'success'})
        send_mail_mock.assert_called_once_with(
            subject='New Message from Portfolio Website',
            message='Name: Visitor\nEmail: visitor@example.test\nMessage: Hello!',
            from_email='sender@example.test',
            recipient_list=['artist@example.test'],
            reply_to=['visitor@example.test'],
            fail_silently=False,
        )

from django import forms

class AssessmentForm(forms.Form):
    def __init__(self, *args, **kwargs):
        # remove 'questions' if passed, to prevent error
        kwargs.pop('questions', None)
        super().__init__(*args, **kwargs)

    # Define your fixed questions here
    question1 = forms.ChoiceField(
        label="How often do you feel stressed?",
        choices=[
            ('never', 'Never'),
            ('sometimes', 'Sometimes'),
            ('often', 'Often'),
            ('always', 'Always'),
        ],
        widget=forms.RadioSelect
    )

    question2 = forms.ChoiceField(
        label="How would you rate your sleep quality?",
        choices=[
            ('excellent', 'Excellent'),
            ('good', 'Good'),
            ('fair', 'Fair'),
            ('poor', 'Poor'),
        ],
        widget=forms.RadioSelect
    )

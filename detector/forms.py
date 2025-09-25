from django import forms

class NewsForm(forms.Form):
    news_text = forms.CharField(
        widget=forms.Textarea(attrs={
            'rows': 5, 
            'cols': 40, 
            'placeholder': 'Enter news text here...'
        })
    )

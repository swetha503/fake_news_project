from django.shortcuts import render
from .forms import NewsForm
import tensorflow as tf
import pickle
from tensorflow.keras.preprocessing.sequence import pad_sequences
import re
import nltk
from nltk.corpus import stopwords

import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"   # Hide INFO and WARNING logs
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"  # Disable oneDNN to stop that exact message

import tensorflow as tf

nltk.download('stopwords')
stop_words = set(stopwords.words('english'))

# Load model & tokenizer
model = tf.keras.models.load_model('detector/model_files/fake_news_model.h5')
with open('detector/model_files/tokenizer.pkl', 'rb') as f:
    tokenizer = pickle.load(f)

max_len = 200

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    text = ' '.join([word for word in text.split() if word not in stop_words])
    return text

def detect_news(request):
    result = ''
    if request.method == 'POST':
        form = NewsForm(request.POST)
        if form.is_valid():
            text = form.cleaned_data['news_text']
            seq = tokenizer.texts_to_sequences([clean_text(text)])
            padded = pad_sequences(seq, maxlen=max_len)
            pred = model.predict(padded)[0][0]
            result = 'Real' if pred > 0.5 else 'Fake'
    else:
        form = NewsForm()
    return render(request, 'detector/home.html', {'form': form, 'result': result})

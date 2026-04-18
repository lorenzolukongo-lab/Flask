from app import app
from flask import Flask, render_template as render
@app.route('/')
def home():
    return render('index.html')
@app.route('/joe')
def list_joe():
    return render('jonafret/liste.html')

@app.route('/viande')
def listviande():
    return render('jonafret/liste-viande.html')
@app.route('/patiserie')
def listpatiserir():
    return render('jonafret/liste-patiserie.html')
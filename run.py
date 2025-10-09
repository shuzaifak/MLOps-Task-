from app import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
    # docker push khan2699/flask-web-app:latest
    # docker login
    # docker build -t khan2699/flask-web-app:latest .



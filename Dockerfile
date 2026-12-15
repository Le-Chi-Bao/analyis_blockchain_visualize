FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    GRADIO_ANALYTICS_ENABLED=False \
    GRADIO_SERVER_NAME=0.0.0.0 \
    GRADIO_SERVER_PORT=7860 \
    DASHBOARD_DATA_ROOT=/dataset \
    HOME=/home/dashboard
WORKDIR /app
COPY requirements-ui.txt ./
RUN pip install --no-cache-dir -r requirements-ui.txt \
    && useradd --create-home --uid 10001 dashboard
COPY src/dashboard.py src/dashboard_data.py src/dashboard_charts.py ./src/
USER dashboard
EXPOSE 7860
HEALTHCHECK --interval=15s --timeout=5s --start-period=45s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:7860/config', timeout=4)" || exit 1
CMD ["python", "src/dashboard.py"]

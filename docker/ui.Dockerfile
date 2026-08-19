FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir uv

COPY pyproject.toml uv.lock ./

RUN uv sync --frozen --no-dev

COPY apps ./apps
COPY packages ./packages

ENV PYTHONPATH=/app

EXPOSE 8501

CMD ["uv", "run", "streamlit", "run", "apps/ui/streamlit_app.py", "--server.address=0.0.0.0", "--server.port=8501"]

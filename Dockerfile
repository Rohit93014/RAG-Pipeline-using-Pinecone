# Base Image
FROM python:3.11-slim

# Set Working Directory
WORKDIR /app

# Copy Project Files
COPY . /app

# Install Dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Expose Streamlit Port
EXPOSE 8501

# Streamlit Configuration
ENV STREAMLIT_SERVER_HEADLESS=true
ENV STREAMLIT_SERVER_PORT=8501
ENV STREAMLIT_SERVER_ADDRESS=0.0.0.0

# Run Streamlit App
CMD ["streamlit", "run", "app.py"]
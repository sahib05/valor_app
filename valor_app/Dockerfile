FROM python:3.9

# Install dependencies
RUN pip install selenium
RUN pip install flask

# Install Firefox and GeckoDriver
RUN apt-get update && apt-get install -y \
    firefox \
    && rm -rf /var/lib/apt/lists/*

# Set display port to avoid crash
ENV DISPLAY=:99

# Create app directory
WORKDIR /app

# Copy script to container
COPY valor_app/scrapper.py .

# Command to execute script
CMD ["python", "scrapper.py"]



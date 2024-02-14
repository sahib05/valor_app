FROM python:3.8-slim-buster
ENV ARCHITECTURE linux64
# Install dependencies
RUN pip install selenium
RUN pip install flask

# Install Firefox and GeckoDriver

# Set display portvoid crash
ENV DISPLAY=:99

# Create app directory
WORKDIR /app

# Copy script to container
COPY valor_app/scrapper.py .

# Command to execute script
CMD ["python", "scrapper.py"]



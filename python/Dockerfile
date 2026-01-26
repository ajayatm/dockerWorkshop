# Use the official Python 3.13 slim image for a smaller footprint
FROM python:3.13-slim

# Set environment variables to ensure python output is logged immediately
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set the working directory
WORKDIR /app

# Set the entrypoint to bash
ENTRYPOINT ["/bin/bash"]
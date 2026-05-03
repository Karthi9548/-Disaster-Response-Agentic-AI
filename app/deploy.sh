#!/bin/bash

# Configuration
# Replace <YOUR_DOCKERHUB_USERNAME> with your actual DockerHub username before running this script
DOCKERHUB_USERNAME="<YOUR_DOCKERHUB_USERNAME>"
IMAGE_NAME="disaster-response-ai"
TAG="latest"

echo "========================================="
echo " Building Docker Image"
echo "========================================="
docker build -t ${IMAGE_NAME}:${TAG} .

echo "========================================="
echo " Tagging Image for DockerHub"
echo "========================================="
docker tag ${IMAGE_NAME}:${TAG} ${DOCKERHUB_USERNAME}/${IMAGE_NAME}:${TAG}

echo "========================================="
echo " Pushing Image to DockerHub"
echo "========================================="
# Ensure you are logged in to docker before running this
# docker login
docker push ${DOCKERHUB_USERNAME}/${IMAGE_NAME}:${TAG}

echo "========================================="
echo " Deployment Complete!"
echo " To run the container locally, use:"
echo " docker run -p 5000:5000 ${DOCKERHUB_USERNAME}/${IMAGE_NAME}:${TAG}"
echo "========================================="

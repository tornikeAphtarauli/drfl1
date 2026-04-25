from django.test import TestCase

from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Category, Products

# Create your tests here.

# class ProductFilterTests(APITestCase):
#     def setUp(self):
#        self.category = Category.objects.create
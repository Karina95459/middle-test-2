from django.test import TestCase
from django.urls import reverse

from .models import Category, Recipe


class RecipeViewsTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Breakfast')

        for index in range(12):
            Recipe.objects.create(
                title=f'Recipe {index}',
                description=f'Description {index}',
                instructions=f'Instructions {index}',
                ingredients=f'Ingredients {index}',
                category=self.category,
            )

    def test_main_view_returns_success_response(self):
        response = self.client.get(reverse('main'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'main.html')

    def test_main_view_returns_ten_random_recipes(self):
        response = self.client.get(reverse('main'))

        self.assertEqual(len(response.context['recipes']), 10)
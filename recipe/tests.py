from django.test import TestCase
from django.urls import reverse

from .models import Category, Recipe


class RecipeViewsTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Breakfast')
        self.other_category = Category.objects.create(name='Dinner')

        for index in range(12):
            Recipe.objects.create(
                title=f'Recipe {index}',
                description=f'Description {index}',
                instructions=f'Instructions {index}',
                ingredients=f'Ingredients {index}',
                category=self.category,
            )

        Recipe.objects.create(
            title='Other category recipe',
            description='Other description',
            instructions='Other instructions',
            ingredients='Other ingredients',
            category=self.other_category,
        )

    def test_main_view_returns_success_response(self):
        response = self.client.get(reverse('main'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'main.html')

    def test_main_view_returns_ten_random_recipes(self):
        response = self.client.get(reverse('main'))

        self.assertEqual(len(response.context['recipes']), 10)

    def test_category_detail_view_returns_recipes_by_category_id(self):
        response = self.client.get(reverse('category_detail', args=[self.category.id]))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'category_detail.html')
        self.assertContains(response, 'Recipe 0')
        self.assertNotContains(response, 'Other category recipe')

    def test_category_detail_view_returns_404_for_missing_category(self):
        response = self.client.get(reverse('category_detail', args=[999]))

        self.assertEqual(response.status_code, 404)
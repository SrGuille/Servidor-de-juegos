from django.test import SimpleTestCase
from .stats import correct_coins_evolution, split_coins_evolution


class CoinsEvolutionTests(SimpleTestCase):
	def test_empty_evolution_is_valid(self):
		self.assertEqual({}, correct_coins_evolution({}))
		self.assertEqual([], split_coins_evolution({}))

	def test_players_without_history_are_grouped(self):
		evolution = {"Ana": [], "Luis": []}

		self.assertEqual(evolution, correct_coins_evolution(evolution))
		self.assertEqual([evolution], split_coins_evolution(evolution))

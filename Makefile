# Pour formater tout les fichiers python de l'API
format:
	@black .

# Linter pour voir si il y a des soucis de formattage
lint:
	@black --check --diff --color .

# Pour tester le code avec l'input de test
test:


.PHONY: format lint test

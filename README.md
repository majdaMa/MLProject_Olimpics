Project for course Uczenie maszynowe 2026/2027
Authors: Magdalena Majda, Franciszek Mocek

### Sources:
Structure: https://mljourney.com/machine-learning-project-structure-best-practices/
Datasets: 
olympic data: https://github.com/ismayc/olympic-moderndive-data/blob/main/README.md
economic data: 


Notatka

zaaktualizowałem requirements możliwe że jest tam aktualnie za dużo bibliotek
by pobrać

linux
source .venv/bin/activate
python -m pip install -r requirements.txt

/src/data/raw_data.py pobiera dane z gita (trochę inne niż to 120 years, bo zaaktualizowane o 2026 itp, ale chyba w tym samym formacie)

/src/data/data_split.py rys funkcji agregującej dane a potem robiącej split tak by nie mieć data leakage

/src/data/datagrouper.py rys przygotowywania danych


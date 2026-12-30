
def split_train_test_by_year(df_agg, target_year, target_season='Summer'):
    """
    Dzieli dane na treningowe i testowe z podziałem na kolory medali.

    Parametry:
    - df_agg: Dane przygotowane do modelowania
    - target_year: Rok, dla którego chcemy przewidzieć medale (np. 2016)
    - target_season: Sezon olimpiady ('Summer' lub 'Winter')

    Zwraca:
    - X_train, y_train: Cechy i cele (Gold_Medals, Silver_Medals, Bronze_Medals) dla zbioru treningowego
    - X_test, y_test: Cechy i cele dla zbioru testowego
    """

    # Filtracja wg sezonu ?może nie?
    df_season = df_agg[df_agg['Season'] == target_season].copy()

    train_data = df_season[df_season['Year'] < target_year]
    test_data = df_season[df_season['Year'] == target_year]

    targets = ['gold', 'silver', 'bronze', 'total']
    features = [col for col in train_data.columns if col not in targets] #features może się zmieniać więc polegamy na target

    X_train = train_data[features]
    y_train = train_data[targets]

    X_test = test_data[features]
    y_test = test_data[targets]

    print(f"Rozmiar zbioru treningowego (lata < {target_year}): {X_train.shape[0]} rekordów")
    print(f"Rozmiar zbioru testowego (rok {target_year}): {X_test.shape[0]} rekordów")
    if not train_data.empty:
         print(f"Lata w zbiorze treningowym: {sorted(train_data['Year'].unique())}")

    return X_train, y_train, X_test, y_test
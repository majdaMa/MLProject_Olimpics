def prepare_olympic_data(df_raw):
    df_clean = df_raw.copy()

    # Tworzymy osobne kolumny dla każdego typu medalu (1 - tak, 0 - nie)
    df_clean['Gold'] = (df_clean['Medal'] == 'Gold').astype(int)
    df_clean['Silver'] = (df_clean['Medal'] == 'Silver').astype(int)
    df_clean['Bronze'] = (df_clean['Medal'] == 'Bronze').astype(int)
    df_clean['Total_Medals'] = df_clean['Medal'].notna().astype(int)

    # Agregacja danych na poziomie kraju, roku i sezonu 
    grouped = df_clean.groupby(['NOC', 'Year', 'Season']).agg(
        Gold_Medals=('Gold', 'sum'),
        Silver_Medals=('Silver', 'sum'),
        Bronze_Medals=('Bronze', 'sum'),
        Total_Medals=('Total_Medals', 'sum'),
        Athletes_Count=('ID', 'nunique'),
        Sports_Count=('Sport', 'nunique'),
        Events_Count=('Event', 'nunique')
    ).reset_index()

    return grouped

def split_train_test_by_year(df_raw, target_year, target_season='Summer'):
    """
    Dzieli dane na treningowe i testowe z podziałem na kolory medali.

    Parametry:
    - df_raw: Surowy DataFrame z danymi o atletach (np. df)
    - target_year: Rok, dla którego chcemy przewidzieć medale (np. 2016)
    - target_season: Sezon olimpiady ('Summer' lub 'Winter')

    Zwraca:
    - X_train, y_train: Cechy i cele (Gold_Medals, Silver_Medals, Bronze_Medals) dla zbioru treningowego
    - X_test, y_test: Cechy i cele dla zbioru testowego
    """
    # Korzystamy ze zgrupowanych danych
    df_agg = prepare_olympic_data(df_raw)

    # Filtracja wg sezonu ?może nie?
    df_season = df_agg[df_agg['Season'] == target_season].copy()

    train_data = df_season[df_season['Year'] < target_year]
    test_data = df_season[df_season['Year'] == target_year]

    targets = ['Gold_Medals', 'Silver_Medals', 'Bronze_Medals', 'Total_Medals']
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
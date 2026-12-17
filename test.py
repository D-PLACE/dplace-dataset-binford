
def test_valid(cldf_dataset, cldf_sqlite_database, cldf_logger):
    assert cldf_dataset.validate(log=cldf_logger)
    issue2 = (
        "select cldf_value from valuetable where cldf_parameterReference = 'B016' and cldf_languageReference = 'B202'",
        '3.05')
    assert cldf_sqlite_database.query(issue2[0])[0][0] == issue2[1]

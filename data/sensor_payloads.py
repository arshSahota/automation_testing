ALARM_TEST_CASES = [
    (35, True),
    (31, True),
    (30, False),
    (24, False),
    (18, False),
    (15, False),
]


TEMPERATURE_CLASSIFICATION_CASES = [
    (17, "LOW_TEMP"),
    (18, "VALID"),
    (25, "VALID"),
    (30, "VALID"),
    (31, "HIGH_TEMP"),
]
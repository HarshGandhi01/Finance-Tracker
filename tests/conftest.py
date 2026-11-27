from datetime import date
from unittest.mock import patch

import pytest
from sqlalchemy import create_engine
import db


@pytest.fixture
def database():
    engine = create_engine("sqlite:///:memory:")
    with patch.object(db, "ENGINE", engine):
        db._INITED = False
        db.init_db()
        yield
    engine.dispose()
    db._INITED = False

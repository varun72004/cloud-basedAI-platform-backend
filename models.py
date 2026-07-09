from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import Float
from sqlalchemy import String
from sqlalchemy import DateTime
from sqlalchemy.sql import func

from database import Base


class Prediction(Base):

    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)

    housing_median_age = Column(Float)

    total_rooms = Column(Float)

    total_bedrooms = Column(Float)

    population = Column(Float)

    households = Column(Float)

    median_income = Column(Float)

    ocean_proximity = Column(String)

    predicted_price = Column(Float)

    created_at = Column(DateTime(timezone=True),
                        server_default=func.now())
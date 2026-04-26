from mangum import Mangum

from src.main import backend_app

handler = Mangum(backend_app, lifespan="auto")

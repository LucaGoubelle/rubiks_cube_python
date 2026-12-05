""" entry point for pygame minx """
from pyminxIHM.pg_view_factory import PGMinxViewFactory

TYPE: str = "master_kilominx"

facto_pg = PGMinxViewFactory()
pg_view = facto_pg.make(TYPE)

pg_view.run()

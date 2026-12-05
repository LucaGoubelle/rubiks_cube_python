""" entry point for pygame """
from pyrubikIHM.pg_view_factory import PGViewFactory

SIZE: int = 7
facto_pg = PGViewFactory()
pg_view = facto_pg.make(SIZE)
        
pg_view.run()

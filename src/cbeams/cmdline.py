from docopt import docopt

from . import __doc__ as root_doc


def parse(version, args):
    return docopt(
        root_doc.format(version=version),
        argv=args,
        version=version
    )


import logging

from jupyter_server.extension.manager import ExtensionPackage
from jupyter_server.extension.utils import get_metadata

import dask_labextension


def test_server_extension_points(caplog):
    logger = logging.getLogger("dask_labextension.test")
    with caplog.at_level(logging.WARNING, logger=logger.name):
        module, points = get_metadata("dask_labextension", logger=logger)

    assert module is dask_labextension
    assert points == [{"module": "dask_labextension"}]
    assert [r for r in caplog.records if r.levelno >= logging.WARNING] == []


def test_extension_package_loads_without_warning(caplog):
    logger = logging.getLogger("dask_labextension.test.pkg")
    with caplog.at_level(logging.WARNING, logger=logger.name):
        pkg = ExtensionPackage(name="dask_labextension", enabled=True, log=logger)

    assert pkg.metadata == [{"module": "dask_labextension"}]
    assert "dask_labextension" in pkg.extension_points
    assert dask_labextension._jupyter_server_extension_paths() == [
        {"module": "dask_labextension"}
    ]
    assert [r for r in caplog.records if r.levelno >= logging.WARNING] == []

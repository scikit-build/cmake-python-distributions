=====
Usage
=====

After :doc:`installing </installation>` the package, the executables ``cmake``,
``cpack``, ``ctest``, and ``ccmake`` will be available in the ``PATH`` and can
be used to configure and build any project. ``ccmake`` (the curses-based
interactive interface) is not included on Windows.

You can also run ``python -m cmake ...`` to invoke ``cmake`` explicitly through
a specific Python installation.

The ``cmake`` module exposes the location of the bundled installation as
``cmake.CMAKE_DATA``, ``cmake.CMAKE_BIN_DIR``, ``cmake.CMAKE_DOC_DIR``, and
``cmake.CMAKE_SHARE_DIR``, along with ``cmake.__version__``.

Calling CMake from an isolated pip build
----------------------------------------

When pip builds a project from source, the build may find the ``cmake``
executable from your active virtual environment on ``PATH``. If pip's build
isolation hides the Python package used by that executable, it fails with
``ModuleNotFoundError: No module named 'cmake'``.

`pip 26.2 <https://pip.pypa.io/en/stable/news/#v26-2>`_ introduced an
experimental mode that runs the build in a separate virtual environment.
To retry the installation from the project's source directory, run

.. code-block:: console

   $ python -m pip install --use-feature=venv-isolation .

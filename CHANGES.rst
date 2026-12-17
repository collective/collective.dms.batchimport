Changelog
=========

2.0.0 (unreleased)
------------------

- Migrated to Plone 6.2 (Python 3 only, Plone 4 support dropped), based on the work started by @laulaz on `plone6`.
  [laulaz, chris-adam]
- Added plone.meta configuration (tox, pre-commit, GitHub Actions).
  [chris-adam]
- Switched to PEP 420 native namespace packages.
  [chris-adam]
- Dropped support for Python 3.10.
  [chris-adam]
- Completed the uninstall profile: Batch import permission reset, Batch importer role removed, profile hidden.
  [chris-adam]
- Removed the ``initialize()`` Zope 2 product leftover.
  [chris-adam]
- Raised the profile version to 1000 (Plone 4 dropped).
  [chris-adam]
- Renamed the robot keyword resource ``ui_plone6.robot`` to ``ui_plone.robot``; ``plone4-bug`` robot tag renamed ``known-bug``.
  [chris-adam]


1.4.0 (2026-01-15)
------------------

- Added file_metadata parameter to import_one and createDocument to set mainfile metadata.
  [chris-adam, sgeulette]

1.3.1 (2024-06-06)
------------------

- Raised ValueError if internal_number_no is already used.
  [sgeulette]

1.3.0 (2022-04-01)
------------------

- Corrected UnicodeEncodeError.
- Removed prefix from filename
- Sort filenames naturally
- Used filename as title if no metadata
- Added script to add metadata (nothing done for now)
  [sgeulette]

1.2.5 (2020-10-07)
------------------

- Test portal type more generically.
  [sgeulette]

1.2.4 (2017-05-30)
------------------

- Set internal_reference_no if not set.
  [sgeulette]
- Added dmsmainfile portal type parameter at creation.
  [sgeulette]

1.2.3 (2016-04-15)
------------------

- Removed useless message.
  [sgeulette]

1.2.2 (2014-11-28)
------------------

- Removed a fake attribute present in the dict passed to createContentInContainer.
  [sgeulette]


1.2.1 (2014-11-27)
------------------

- Return created objects
  [sgeulette]


1.2 (2014-10-24)
----------------

- Added specific role and permission to call batchimport view
  [sgeulette]


1.1 (2014-03-24)
----------------

- Remove useless parameter
  [sgeulette]
- Don't force title
  [sgeulette]
- Skip useless directories
  [sgeulette]
- Apply default_value only if necessary
  [sgeulette]
- Pep8 corrections
  [sgeulette]

1.0 (2014-03-20)
----------------
- Improvements
  [Frédéric Péters]
- Use adopt_user to create document and main file
  [sgeulette]
- add a new @@fileimport endpoint
  [cedricmessiant]
- Added configlet
  [Frédéric Péters]
- Some improvements
  [sgeulette]
- Read and import of files
  [Frédéric Péters, David Convent]
- Package created using templer
  [cedricmessiant]

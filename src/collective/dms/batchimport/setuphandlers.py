from plone import api
from plone.base.interfaces import INonInstallable
from zope.interface import implementer


ROLE = "Batch importer"


@implementer(INonInstallable)
class HiddenProfiles:
    def getNonInstallableProfiles(self):
        return ["collective.dms.batchimport:uninstall"]


def uninstall(context):
    """Remove the Batch importer role: a rolemap.xml can only add roles."""
    portal = api.portal.get()
    portal._delRoles([ROLE])
    role_manager = portal.acl_users.portal_role_manager
    if ROLE in role_manager.listRoleIds():
        role_manager.removeRole(ROLE)

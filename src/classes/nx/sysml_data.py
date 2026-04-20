import classes.models.component as component

class SysMLData():
    """ store sysml model after reading from json file
    """

    def __init__(self) -> None:
        """ create new sysml data object
        
            Parameters
            ----------

            Returns
            -------
        """
        self._project_id = ""
        self._commit_id = ""

        self._component = ""

    @property
    def project_id(self):
        return self._project_id
    
    @project_id.setter
    def project_id(self, value):
        self._project_id = value

    @property
    def commit_id(self):
        return self._commit_id
    
    @commit_id.setter
    def commit_id(self, value):
        self._commit_id = value

    @property
    def component(self):
        return self._component
    
    @component.setter
    def component(self, value):
        self._component = value
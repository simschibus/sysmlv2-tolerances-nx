import logging

import NXOpen

class NXDatumLetter():
    """ provide logic to use new datum letter each time
    """

    def __init__(self, initial_position) -> None:
        """ create new nx datum letter object
        
            Parameters
            ----------
            initial_position : NXOpen.Point3d
                initial spatial position of datum letter

            Returns
            -------
        """
        self._index = 0
        self._letter = ["A", "B", "C", "D", "E", "F", "G"]
        self._initial_position = initial_position

    def use_letter(self):
        """ provides available datum letter

            Parameters
            ----------

            Returns
            -------
            str
            NXOpen.Point
        """

        if self._index < len(self._letter):
            letter = self._letter[self._index]
        else:
            logging.error("All available datum letters already used!")
            return None, None
        
        position = NXOpen.Point3d(self._initial_position.X,
                                  self._initial_position.Y,
                                  self._initial_position.Z + 10 * self._index)

        self._index = self._index + 1
        return letter, position

        

        
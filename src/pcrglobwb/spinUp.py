import glob
import logging
import math
import os
import shutil

from pcrglobwb.common import virtualOS as vos

logger = logging.getLogger(__name__)


class SpinUp:

    def __init__(self, iniItems):

        self.noSpinUps = None

        # number of soil layers (excluding groundwater)
        self.numberOfLayers = int(
            iniItems.landSurfaceOptions["numberOfUpperSoilLayers"]
        )

        # option to save the netCDF files of the latest spin-up cycle
        self.spinUpOutputDir = None
        if "spinUpOutputDir" in iniItems.globalOptions:
            self.outNCDir = str(iniItems.outNCDir)
            if iniItems.globalOptions["spinUpOutputDir"] not in ["None", "False"]:
                self.spinUpOutputDir = vos.getFullPath(
                    iniItems.globalOptions["spinUpOutputDir"], self.outNCDir
                )
            if iniItems.globalOptions["spinUpOutputDir"] == "True":
                self.spinUpOutputDir = f"{self.outNCDir}/spin-up/"

        self.setupConvergence(iniItems)

    def setupConvergence(self, iniItems):

        self.noSpinUps = int(iniItems.globalOptions["maxSpinUpsInYears"])

        self.minConvForTotlSto = float(iniItems.globalOptions["minConvForTotlSto"])
        self.minConvForSoilSto = float(iniItems.globalOptions["minConvForSoilSto"])
        self.minConvForGwatSto = float(iniItems.globalOptions["minConvForGwatSto"])
        self.minConvForChanSto = float(iniItems.globalOptions["minConvForChanSto"])

        # TODO: including the convergence of ResvSto (reservoir storage)

        # directory for end states (PCRaster maps)
        self.endStateDir = iniItems.endStateDir

    def soilStorageVolume(self, state, cellAreaMap):

        if self.numberOfLayers == 2:
            # (m3)
            return vos.getMapVolume(
                state["landSurface"]["topWaterLayer"]
                + state["landSurface"]["storUpp"]
                + +state["landSurface"]["storLow"]
                + state["groundwater"]["storGroundwater"],
                cellAreaMap,
            )

        if self.numberOfLayers == 3:
            # (m3)
            return vos.getMapVolume(
                state["landSurface"]["topWaterLayer"]
                + state["landSurface"]["storUpp000005"]
                + state["landSurface"]["storUpp005030"]
                + state["landSurface"]["storLow030150"]
                + state["groundwater"]["storGroundwater"],
                cellAreaMap,
            )

    def groundwaterStorageVolume(self, state, cellAreaMap):
        # (m3)
        return vos.getMapVolume(state["groundwater"]["storGroundwater"], cellAreaMap)

    def channelStorageVolume(self, state, cellAreaMap):
        # (m3)
        return vos.getMapVolume(state["routing"]["channelStorage"], cellAreaMap)

    def totalStorageVolume(self, state, cellAreaMap):
        # (m3)
        return (
            self.soilStorageVolume(state, cellAreaMap)
            + self.groundwaterStorageVolume(state, cellAreaMap)
            + vos.getMapVolume(
                state["landSurface"]["interceptStor"]
                + state["landSurface"]["snowFreeWater"]
                + state["landSurface"]["snowCoverSWE"],
                cellAreaMap,
            )
        )

    def checkConvergence(self, beginState, endState, spinUpRun, cellAreaMap):

        beginSoilSto = max(1e-20, self.soilStorageVolume(beginState, cellAreaMap))
        endSoilSto = self.soilStorageVolume(endState, cellAreaMap)

        convSoilSto = math.fabs(100 * (endSoilSto - beginSoilSto) / beginSoilSto)

        logger.info(
            f"Delta SoilStorage = {convSoilSto:.2f} percent ; SpinUp No. {spinUpRun} of {self.noSpinUps}"
        )

        beginGwatSto = max(
            1e-20, self.groundwaterStorageVolume(beginState, cellAreaMap)
        )
        endGwatSto = self.groundwaterStorageVolume(endState, cellAreaMap)

        convGwatSto = math.fabs(100 * (endGwatSto - beginGwatSto) / beginGwatSto)

        logger.info(f"Delta GwatStorage = {convGwatSto:.2f} percent")

        beginChanSto = max(1e-20, self.channelStorageVolume(beginState, cellAreaMap))
        endChanSto = self.channelStorageVolume(endState, cellAreaMap)

        convChanSto = math.fabs(100 * (endChanSto - beginChanSto) / beginChanSto)

        logger.info(f"Delta ChanStorage = {convChanSto:.2f} percent")

        beginTotlSto = max(1e-20, self.totalStorageVolume(beginState, cellAreaMap))
        endTotlSto = self.totalStorageVolume(endState, cellAreaMap)

        convTotlSto = math.fabs(100 * (endTotlSto - beginTotlSto) / beginTotlSto)

        logger.info(f"Delta TotlStorage = {convTotlSto:.2f} percent")

        if self.spinUpOutputDir is not None:
            logger.info(f"Moving spin-up netcdf files to {self.spinUpOutputDir}")

            # clean up the spin-up directory
            if os.path.exists(self.spinUpOutputDir):
                shutil.rmtree(self.spinUpOutputDir)
            os.makedirs(self.spinUpOutputDir)

            # including the subdirectories of coupled models (e.g. wofost/)
            for filename in glob.glob(
                os.path.join(self.outNCDir, "**", "*.nc"), recursive=True
            ):
                relative = os.path.relpath(filename, self.outNCDir)
                target = os.path.join(self.spinUpOutputDir, relative)
                # the spin-up directory can be within the netCDF directory
                if os.path.commonpath(
                    [os.path.abspath(filename), os.path.abspath(self.spinUpOutputDir)]
                ) == os.path.abspath(self.spinUpOutputDir):
                    continue
                os.makedirs(os.path.dirname(target), exist_ok=True)
                shutil.move(filename, target)

        return (
            convSoilSto <= self.minConvForSoilSto
            and convGwatSto <= self.minConvForGwatSto
            and convChanSto <= self.minConvForChanSto
            and convTotlSto <= self.minConvForTotlSto
        )

# SPDX-FileCopyrightText: Aresys S.r.l. <info@aresys.it>
# SPDX-License-Identifier: MIT

"""Product folder channel iteration utilities."""

from collections.abc import Callable, Iterator

from aresys_io.product.metadata.channel import MetaData
from aresys_io.product.metadata.elements import AntennaPolarization, SwathPolarization
from aresys_io.product.metadata.io import read_metadata
from aresys_io.product.pf.product_folder import ProductFolder

__all__ = ["iter_antenna_channels", "iter_channels", "iter_channels_generator"]


MetaDataFilter = Callable[[MetaData], bool]


def define_swathinfo_filter(
    polarization: SwathPolarization | list[SwathPolarization] | None = None,
    swath: str | None = None,
) -> MetaDataFilter:
    if polarization is None and swath is None:
        msg = "No filtering fields have been defined"
        raise RuntimeError(msg)

    if not isinstance(polarization, list) and polarization is not None:
        polarization = [polarization]

    def swath_info_filter(metadata: MetaData) -> bool:
        """Filter out the input metadata file to match the polarization and/or swath name.

        Parameters
        ----------
        metadata : MetaData
            metadata object to be checked

        Returns
        -------
        bool
            boolean matching result
        """
        polarization_ok = polarization is None or metadata.swath_info.polarization in polarization

        swath_ok = swath is None or metadata.swath_info.swath == swath

        return polarization_ok and swath_ok

    return swath_info_filter


def define_antenna_info_filter(
    polarization: AntennaPolarization | list[AntennaPolarization] | None = None,
    swath: str | None = None,
) -> MetaDataFilter:
    if polarization is None and swath is None:
        msg = "No filtering fields have been defined"
        raise RuntimeError(msg)

    if not isinstance(polarization, list) and polarization is not None:
        polarization = [polarization]

    def antenna_info_filter(metadata: MetaData) -> bool:
        polarization_ok = (
            polarization is None or metadata.antenna_info.polarization in polarization
        )
        swath_ok = swath is None or metadata.antenna_info.acquisition_beam == swath
        return polarization_ok and swath_ok

    return antenna_info_filter


def iter_channels_generator(
    product: ProductFolder,
    filter_func: MetaDataFilter | None = None,
) -> Iterator[tuple[int, MetaData]]:
    """Channel iteration generator that yields channel id and channel metadata.

    If a filter MetaDataFilter-like function is provided, the output yielded is restricted only
    to channels matching the filtering conditions.

    Parameters
    ----------
    product : ProductFolder
        product folder from which to get the channels
    filter_func : MetaDataFilter | None, optional
        filtering MetaDataFilter-like function, by default None

    Yields
    ------
    Iterator[Tuple[int, MetaData]]
        channel id,
        channel metadata object
    """
    for ch_index in product.channel_ids:
        metadata = read_metadata(product.channel_metadata_path(ch_index))

        if filter_func is None or filter_func(metadata):
            yield ch_index, metadata


def iter_channels(
    product: ProductFolder,
    polarization: SwathPolarization | list[SwathPolarization] | None = None,
    swath: str | None = None,
) -> Iterator[tuple[int, MetaData]]:
    """Channels iterator with optional SwathInfo filter pre-configured.

    Channel polarization and swath are retrieved from the SwathInfo metadata section

    Parameters
    ----------
    product : ProductFolder
        product folder from which to get the channels
    polarization : SwathPolarization | list[SwathPolarization] | None, optional
        polarizations to be filtered, it can be a single value or a list of polarizations,
        by default None
    swath : str | None, optional
        swath name to be filtered, by default None

    Yields
    ------
    Iterator[Tuple[int, MetaData]]
        channel id,
        channel metadata object
    """
    swath_info_filter: MetaDataFilter | None = None
    if polarization is not None or swath is not None:
        swath_info_filter = define_swathinfo_filter(polarization=polarization, swath=swath)

    yield from iter_channels_generator(product=product, filter_func=swath_info_filter)


def iter_antenna_channels(
    product: ProductFolder,
    polarization: AntennaPolarization | list[AntennaPolarization] | None = None,
    swath: str | None = None,
) -> Iterator[tuple[int, MetaData]]:
    """Channels iterator with optional AntennaInfo filter pre-configured.

    Channel polarization and swath are retrieved from the AntennaInfo metadata section

    Parameters
    ----------
    product : ProductFolder
        product folder from which to get the channels
    polarization : AntennaPolarization | list[AntennaPolarization] | None, optional
        polarizations to be filtered, it can be a single value or a list of polarizations,
        by default None
    swath : str | None, optional
        swath name to be filtered, by default None

    Yields
    ------
    Iterator[Tuple[int, MetaData]]
        channel id,
        channel metadata object
    """
    antenna_info_filter: MetaDataFilter | None = None
    if polarization is not None or swath is not None:
        antenna_info_filter = define_antenna_info_filter(polarization=polarization, swath=swath)

    yield from iter_channels_generator(product=product, filter_func=antenna_info_filter)

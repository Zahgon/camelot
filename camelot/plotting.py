"""Plotting functions usefull for visual debugging."""

from pdfminer.layout import LTTextLineVertical


try:
    import matplotlib.patches as patches
    import matplotlib.pyplot as plt
except ImportError:
    _HAS_MPL = False
else:
    _HAS_MPL = True

from .utils import bbox_from_str
from .utils import bbox_from_textlines
from .utils import get_textline_coords


def extend_axe_lim(ax, bbox, margin=10):
    """Ensure the ax limits include the input bbox."""
    pass


def draw_labeled_bbox(
    ax,
    bbox,
    text,
    color="black",
    linewidth=3,
    linestyle="solid",
    label_pos="top,left",
    fontsize=12,
):
    """Utility drawing function to draw a box with an associated text label.

    Parameters
    ----------
    ax : matplotlib.axes.Axes
        matplotlib.axes.Axes (optional)
    bbox : [type]
        boundingbox
    text : string
        The text to be placed inside the box.
    color : str, optional
        The color of the box, by default "black"
    linewidth : int, optional
        The linewidth of the box, by default 3
    linestyle : str, optional
        The matplotlib linestyle, by default "solid"
    label_pos : str, optional
        The label postiion, by default "top,left"
    fontsize : int, optional
        The fontsize of the text in the box, by default 12
    """
    pass


def draw_pdf(table, ax):
    """Draw the content of the table's source pdf into the passed subplot.

    Parameters
    ----------
    table : camelot.core.Table
    ax : matplotlib.axes.Axes (optional)
    """
    pass


def draw_parse_constraints(table, ax):
    """Draw any user provided constraints (area, region, columns, etc).

    Parameters
    ----------
    table : camelot.core.Table
    ax : matplotlib.axes.Axes (optional)
    """
    pass


def draw_text(table, ax):
    """Draw text, horizontal in blue, vertical in red.

    Parameters
    ----------
    table : camelot.core.Table
    ax : matplotlib.axes.Axes (optional)
    """
    pass


def prepare_plot(table, ax=None):
    """Initialize plot and draw common components.

    Parameters
    ----------
    table : camelot.core.Table
    ax : matplotlib.axes.Axes (optional)

    Returns
    -------
    ax : matplotlib.axes.Axes
    """
    pass


class PlotMethods:
    """Classmethod for plotting methods."""

    def __call__(self, table, kind="text", filename=None, ax=None):
        """Plot elements found on PDF page based on kind specified.

        Useful for debugging and playing with different
        parameters to get the best output.

        Parameters
        ----------
        table: camelot.core.Table
            A Camelot Table.
        kind : str, optional (default: 'text')
            {'text', 'grid', 'contour', 'joint', 'line',
                'network_table_search'}
            The element type for which a plot should be generated.
        filename: str, optional (default: None)
            Absolute path for saving the generated plot.
        ax : matplotlib.axes.Axes (optional)

        Returns
        -------
        fig : matplotlib.fig.Figure

        """
        if not _HAS_MPL:
            raise ImportError("matplotlib is required for plotting.")

        if table.flavor == "lattice" and kind in ["textedge"]:
            raise NotImplementedError(f"Lattice flavor does not support kind={kind!r}")
        if table.flavor != "lattice" and kind in ["line"]:
            raise NotImplementedError(
                f"{table.flavor} flavor does not support kind={kind!r}"
            )

        plot_method = getattr(self, kind)
        if filename is not None:
            fig = plot_method(table, ax)
            fig.savefig(filename)
            return None

        return plot_method(table, ax)

    def text(self, table, ax=None):
        """Generate a plot for all text elements present on the PDF page.

        Parameters
        ----------
        table : camelot.core.Table
        ax : matplotlib.axes.Axes (optional)

        Returns
        -------
        fig : matplotlib.fig.Figure

        """
        pass

    @staticmethod
    def grid(table, ax=None):
        """Generate a plot for the detected table grids on the PDF page.

        Parameters
        ----------
        table : camelot.core.Table
        ax : matplotlib.axes.Axes (optional)

        Returns
        -------
        fig : matplotlib.fig.Figure

        """
        pass

    @staticmethod
    def contour(table, ax=None):
        """Generate a plot for all table boundaries present on the PDF page.

        Parameters
        ----------
        table : camelot.core.Table
        ax : matplotlib.axes.Axes (optional)

        Returns
        -------
        fig : matplotlib.fig.Figure

        """
        pass

    @staticmethod
    def textedge(table, ax=None):
        """Generate a plot for relevant textedges.

        Parameters
        ----------
        table : camelot.core.Table
        ax : matplotlib.axes.Axes (optional)

        Returns
        -------
        fig : matplotlib.fig.Figure

        """
        pass

    @staticmethod
    def joint(table, ax=None):
        """Generate a plot for all line intersections present on the PDF page.

        Parameters
        ----------
        table : camelot.core.Table
        ax : matplotlib.axes.Axes (optional)

        Returns
        -------
        fig : matplotlib.fig.Figure

        """
        pass

    @staticmethod
    def line(table, ax=None):
        """Generate a plot for all line segments present on the PDF page.

        Parameters
        ----------
        table : camelot.core.Table
        ax : matplotlib.axes.Axes (optional)

        Returns
        -------
        fig : matplotlib.fig.Figure

        """
        pass

    @staticmethod
    def network_table_search(table, ax=None):
        """Generate a plot illustrating the steps of the network table search.

        Parameters
        ----------
        table : camelot.core.Table
        ax : matplotlib.axes.Axes (optional)

        Returns
        -------
        fig : matplotlib.fig.Figure
        """
        pass

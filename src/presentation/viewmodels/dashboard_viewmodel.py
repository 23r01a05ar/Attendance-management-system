"""Dashboard ViewModel."""

from PyQt5.QtCore import QObject, pyqtSignal
from src.application.use_cases.get_dashboard_stats_use_case import GetDashboardStatsUseCase
from src.core.exceptions import DatabaseError

class DashboardViewModel(QObject):
    """ViewModel for the Home Dashboard."""

    stats_loaded = pyqtSignal(dict)
    error_occurred = pyqtSignal(str)

    def __init__(self, get_stats_uc: GetDashboardStatsUseCase):
        """Initializes the ViewModel.

        Args:
            get_stats_uc: Use case for fetching dashboard statistics.
        """
        super().__init__()
        self._get_stats_uc = get_stats_uc

    def load_stats(self) -> None:
        """Loads dashboard statistics and emits them."""
        try:
            stats = self._get_stats_uc.execute()
            self.stats_loaded.emit(stats)
        except DatabaseError as e:
            self.error_occurred.emit(f"Database error: {e}")
        except Exception as e:
            self.error_occurred.emit(f"Unexpected error: {e}")

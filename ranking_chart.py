"""Compact score chart for the three demonstration messages."""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QGridLayout, QLabel, QProgressBar, QWidget


class RankingChart(QWidget):
    def __init__(self):
        super().__init__()
        title_text = 'Демо нұсқалардың балдары (0–100)'
        self.setAccessibleName(title_text)

        layout = QGridLayout(self)
        layout.setContentsMargins(0, 2, 0, 4)
        layout.setHorizontalSpacing(12)
        layout.setVerticalSpacing(5)
        layout.setColumnStretch(1, 1)

        title = QLabel(title_text)
        title.setStyleSheet('font-weight: 600;')
        layout.addWidget(title, 0, 0, 1, 3)

        self.rows = []
        for index in range(1, 4):
            name = QLabel()
            bar = QProgressBar()
            bar.setRange(0, 10_000)
            bar.setTextVisible(False)
            bar.setFixedHeight(13)
            value = QLabel(alignment=Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
            self.rows.append((name, bar, value))
            layout.addWidget(name, index, 0)
            layout.addWidget(bar, index, 1)
            layout.addWidget(value, index, 2)

        self.set_scores([])

    def set_scores(self, ranking):
        """Display up to three ranked messages and their scores out of 100."""
        for index, (name, bar, value) in enumerate(self.rows):
            visible = index < len(ranking)
            for widget in (name, bar, value):
                widget.setVisible(visible)
            if visible:
                score, _, _, _, _, message = ranking[index]
                label = f"№{message['id']}"
                number = f'{score:.2f}'.replace('.', ',')
                name.setText(label)
                bar.setValue(round(score * 100))
                bar.setAccessibleName(f'Хабарлама {label}')
                bar.setAccessibleDescription(f'100 балдың ішінен {number}')
                value.setText(number)
        self.setVisible(bool(ranking))

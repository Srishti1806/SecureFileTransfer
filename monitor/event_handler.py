"""
Filesystem Event Handler
"""

from watchdog.events import FileSystemEventHandler

from monitor.file_monitor import FileMonitor


class MonitorEventHandler(FileSystemEventHandler):

    def on_created(self, event):

        if not event.is_directory:

            FileMonitor.process_event(
                "CREATED",
                event.src_path
            )

    def on_deleted(self, event):

        if not event.is_directory:

            FileMonitor.process_event(
                "DELETED",
                event.src_path
            )

    def on_modified(self, event):

        if not event.is_directory:

            FileMonitor.process_event(
                "MODIFIED",
                event.src_path
            )

    def on_moved(self, event):

        if not event.is_directory:

            FileMonitor.process_event(
                "MOVED",
                event.src_path,
                event.dest_path
            )
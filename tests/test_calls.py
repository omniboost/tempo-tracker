import unittest
from unittest import mock

from tempo_tracker import calls

INTERFACE = 87  # audio-interface met in- en uitgangen
BROWSER = 501


class MicrophoneInUseTest(unittest.TestCase):
    def in_use(self, objects, flags):
        with mock.patch.object(calls, "_object_ids", side_effect=lambda selector: objects.get(selector, [])), \
                mock.patch.object(calls, "_flag", side_effect=lambda object_id, selector: (object_id, selector) in flags), \
                mock.patch.object(calls, "_size", return_value=4):
            return calls._microphone_in_use()

    def test_playing_sound_on_an_interface_with_inputs_is_not_a_call(self):
        objects = {calls.PROCESSES: [BROWSER], calls.DEVICES: [INTERFACE]}
        self.assertFalse(self.in_use(objects, {(INTERFACE, calls.RUNNING_SOMEWHERE)}))

    def test_a_process_using_the_microphone_is_a_call(self):
        objects = {calls.PROCESSES: [BROWSER], calls.DEVICES: [INTERFACE]}
        self.assertTrue(self.in_use(objects, {(BROWSER, calls.PROCESS_RUNNING_INPUT)}))

    def test_without_a_process_list_the_device_decides(self):
        self.assertTrue(self.in_use({calls.DEVICES: [INTERFACE]}, {(INTERFACE, calls.RUNNING_SOMEWHERE)}))

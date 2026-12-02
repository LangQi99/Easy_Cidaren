import threading
import unittest
from concurrent.futures import ThreadPoolExecutor

import api.request_header as request_header


class RequestSessionIsolationTests(unittest.TestCase):
    session_names = (
        'rqs_session',
        'rqs2_session',
        'rqs3_session',
        'class_task_request',
        'rsq_self_built',
    )

    def setUp(self):
        self.original_token = request_header.Token
        self.original_sessions = {
            name: getattr(request_header, name) for name in self.session_names
        }
        request_header.set_token('parallel-session-test')

    def tearDown(self):
        for name in self.session_names:
            session = getattr(request_header, name)
            if hasattr(session, 'close'):
                session.close()
            setattr(request_header, name, self.original_sessions[name])
        request_header.Token = self.original_token

    def test_isolated_context_uses_thread_local_sessions(self):
        shared_session = request_header.get_session('rqs_session')
        barrier = threading.Barrier(2)

        def capture_session():
            with request_header.isolated_session_context():
                session = request_header.get_session('rqs_session')
                token = session.headers['Usertoken']
                barrier.wait(timeout=5)
                return session, token

        with ThreadPoolExecutor(max_workers=2) as executor:
            results = list(executor.map(lambda _: capture_session(), range(2)))

        self.assertIsNot(results[0][0], results[1][0])
        self.assertEqual([token for _, token in results], ['parallel-session-test'] * 2)
        self.assertIs(request_header.get_session('rqs_session'), shared_session)


if __name__ == '__main__':
    unittest.main()

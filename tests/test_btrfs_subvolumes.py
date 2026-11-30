from pathlib import Path

from archinstall.lib.models.device import SubvolumeModification


def test_subvolume_parse_args() -> None:
	subvols = SubvolumeModification.parse_args(
		[
			{'name': '@', 'mountpoint': '/'},
			{'name': '@home', 'mountpoint': '/home'},
		],
	)

	assert subvols == [
		SubvolumeModification(Path('@'), Path('/')),
		SubvolumeModification(Path('@home'), Path('/home')),
	]
	assert subvols[0].is_default_root()

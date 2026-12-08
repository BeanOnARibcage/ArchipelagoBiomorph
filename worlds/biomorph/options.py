from Options import PerGameCommonOptions, Choice
from dataclasses import dataclass

class HiddenItemsDict(dict):
	"""A dict with hidden items which can be read with subscripting or tested for with the in operator,
	but which don't appear in keys(), values(), items(), or when iterating through the dictionary."""
	def __init__(self, exposed: dict, hidden: dict):
		self.update(exposed)
		self.hidden = hidden
		if isinstance(exposed, HiddenItemsDict):
			self.hidden.update(exposed.hidden)
	def __getitem__(self, key):
		if key in self.hidden and not super().__contains__(key):
			return self.hidden[key]
		else:
			return super().__getitem__(key)
	def __contains__(self, key):
		return key in self.hidden or super().__contains__(key)
	def get(self, key, default=None, /):
		if key in self:
			return self[key]
		else:
			return default
	def copy(self):
		return HiddenItemsDict(super().copy(), self.hidden.copy())
	
class HiddenOptionsChoice(Choice):
	"""A Choice option that accepts unlisted values, which can be created with attributes named
	hidden_option_... instead of option_..."""
	def __init_subclass__(cls):
		hidden_options = {name[14:]: id for name, id in cls.__dict__.items() if name.startswith("hidden_option_")}
		assert set(hidden_options.keys()).intersection(set(cls.options.keys())) == set()
		assert set(hidden_options.values()).intersection(set(cls.options.values())) == set()
		cls.options = HiddenItemsDict(cls.options, hidden_options)
		cls.name_lookup = HiddenItemsDict(cls.name_lookup, {id: name for name, id in hidden_options.items()})
		
	@classmethod
	def from_text(cls, text: str):
		text = text.lower()
		if text in cls.options:
			return cls(cls.options[text])
		else:
			return super().from_text(text)
	
	@classmethod
	def from_any(cls, data):
		if type(data) == int and data in cls.name_lookup:
			return cls(data)
		else:
			return cls.from_text(str(data))

class ReduceShopPrices(Choice):
	"""Whether to reduce some or all shop
	prices to 20% of their normal value.
	Choosing early will only reduce the
	prices of shop items that you could
	gain access to before getting out of
	Blightmoor."""
	
	option_none = 0
	option_early = 1
	option_all = 2
	
	default = option_early
	display_name = "Reduce Shop Prices"
	
class PokingTheMonsterRequirements(Choice):
	"""Which of the items required to get out
	of Blightmoor should be randomized.
	
	All: the wrench, the SAFE kit, and all
	the tracking center blueprints will be
	placed randomly.
	
	Wrench Only: the SAFE kit and the first
	tracking center blueprint will be placed
	in their original locations.
	
	None: the wrench, the SAFE kit, and the
	first tracking center blueprint will all
	be placed in their original locations."""
	
	option_all = 0
	option_wrench_only = 1
	option_none = 2
	
	default = option_wrench_only
	display_name = "Poking the Monster Requirements"

class StartingWeapon(HiddenOptionsChoice):
	"""Which weapon you'll pick up at the
	beginning of the game.
	
	Any: a completely random starting weapon.
	
	Chargeless: a random starting weapon,
	limited to only the ones that can't 
	run out of charges.

	Other options let you choose a specific
	weapon to start with. Use weights for a
	custom weapon pool."""

	option_any = 0
	option_chargeless = 1
	
	option_the_bruisers = 2
	option_phoenix_blow = 3
	
	option_the_executioner = 5
	option_pain_legion = 6
	option_shadow_sting = 7
	option_ferrox_specter = 8
	option_calamity_bringer = 9
	
	option_fubirang_biomorph = 15
	option_scarbyttle_biomorph = 16
	option_toroth_biomorph = 17
	option_sorios_biomorph = 18
	option_klerek_biomorph = 19
	option_skrasos_biomorph = 20
	option_spyrux_biomorph = 21
	option_roltys_biomorph = 22
	
	hidden_option_little_helper = 100
	
	default = option_any
	display_name = "Starting Weapon"
	

@dataclass
class BiomorphOptions(PerGameCommonOptions):
	starting_weapon: StartingWeapon
	reduce_shop_prices: ReduceShopPrices
	poking_the_monster_requirements: PokingTheMonsterRequirements
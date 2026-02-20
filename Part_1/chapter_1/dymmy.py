import collections

Card = collections.namedtuple("Card",["rank","suite"])
class FrechDeck:
    ranks = [str(n) for n in range(2,11) ] + list("JKQA")
    suites = "spade diamond club heart".splits()
    
    def __init__(self):
        self._cards = [Card(rank, suit) for suit in self.suites
                                        for rank in self.ranks]
        
        def __len__(self):
            return len(self._card)
        
        def __getitem__(self,postiton):
            return self._card[postiton]



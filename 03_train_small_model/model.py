"""Tiny randomly initialized causal transformer. No pretrained weights."""
import torch
from torch import nn

class TinyLM(nn.Module):
    def __init__(self, vocab_size, width=64, heads=4, layers=2, context=64):
        super().__init__()
        self.context = context
        self.token = nn.Embedding(vocab_size, width)
        self.position = nn.Embedding(context, width)
        block = nn.TransformerEncoderLayer(width, heads, width*4, dropout=0.0,
                                           batch_first=True, norm_first=True)
        self.blocks = nn.TransformerEncoder(block, layers, enable_nested_tensor=False)
        self.norm = nn.LayerNorm(width)
        self.head = nn.Linear(width, vocab_size)

    def forward(self, x):
        n = x.shape[1]
        h = self.token(x) + self.position(torch.arange(n, device=x.device))
        mask = torch.triu(torch.ones(n,n,device=x.device,dtype=torch.bool),diagonal=1)
        return self.head(self.norm(self.blocks(h,mask=mask)))

    @torch.no_grad()
    def generate(self, ids, count=40, seed=42, temperature=0.8):
        self.eval()
        rng = torch.Generator(device='cpu').manual_seed(seed)
        x = torch.tensor([ids],dtype=torch.long)
        for _ in range(count):
            logits = self(x[:,-self.context:])[0,-1] / temperature
            nxt = torch.multinomial(torch.softmax(logits,dim=-1),1,generator=rng)
            yield int(nxt)
            x = torch.cat([x,nxt.reshape(1,1)],dim=1)

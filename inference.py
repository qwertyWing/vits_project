import matplotlib.pyplot as plt
import IPython.display as ipd

import os
import sys
import re
import json
import math
import torch
from torch import nn
from torch.nn import functional as F
from torch.utils.data import DataLoader

import commons
import utils
from data_utils import TextAudioLoader, TextAudioCollate, TextAudioSpeakerLoader, TextAudioSpeakerCollate
from models import SynthesizerTrn
from text.symbols import symbols
from text import text_to_sequence

from scipy.io.wavfile import write


def get_text(text, hps):
    text = re.sub('[\s+]', ' ', text)
    text_norm = text_to_sequence(text, hps.data.text_cleaners)
    if hps.data.add_blank:
        text_norm = commons.intersperse(text_norm, 0)
    text_norm = torch.LongTensor(text_norm)
    return text_norm


# Inference
hps = utils.get_hparams_from_file("./configs/kim.json")
net_g = SynthesizerTrn(
    len(symbols),
    hps.data.filter_length // 2 + 1,
    hps.train.segment_size // hps.data.hop_length,
    n_speakers=hps.data.n_speakers,
    **hps.model).cuda()
_ = net_g.eval()

_ = utils.load_checkpoint(f"/workspace/G_289000.pth", net_g, None)

text_list = [
    "안녕하세요! 소파 배출을 도와드리겠습니다. 품목 소파 지역 노원구 배출 수수료  소파베드 모든 규격 10,000원 소파 스툴 가로 60cm 이상 4,000원  소파 스툴 가로 60cm 미만 3,000원  카우치 소파 2인용 10,000원  카우치 소파 3인용 15,000원 배출 방법에 대해서도 안내해드릴까요?"
]



speed = 0.8
for idx, text in enumerate(text_list):
    stn_tst = get_text(text, hps)
    with torch.no_grad():
        x_tst = stn_tst.cuda().unsqueeze(0)
        x_tst_lengths = torch.LongTensor([stn_tst.size(0)]).cuda()
        audio = net_g.infer(x_tst, x_tst_lengths, noise_scale=.667, noise_scale_w=0.8, length_scale=1/speed)[0][0,0].data.cpu().float().numpy()
    write(f'/workspace/G_10000/test2_165000_{idx}_x08.wav', hps.data.sampling_rate, audio)
    print(f'G_10000_{idx} 음성 합성 완료')
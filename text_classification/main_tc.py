import os

from argparse import ArgumentParser
from algo import (
    PITOME,
    TOME,
    NONE,
)
from tasks.tc.engine import Engine, BERT_BASE
    

TASKS = [
    'sst2',
    'imdb',
]

model_dict = {
    BERT_BASE: 'BERT-B',
}

if __name__ == "__main__":
    import pathlib
    parser = ArgumentParser()
    parser.add_argument("--task", default="imdb", choices=TASKS,
                        help="choose an LRA dataset from available options")
    parser.add_argument("--algo", default=PITOME, choices=[NONE, TOME, PITOME],
                        help="choose a token merging method")
    parser.add_argument("--model", default=BERT_BASE, choices=[BERT_BASE],
                        help="choose a text classification model")
    parser.add_argument("--ratio", default=0.55, help="remain ratio")
    parser.add_argument('--eval', action='store_true', help='Perform evaluation only')
    parser.add_argument("--alpha", default=1.0, type=float)
    args = parser.parse_args()
    task_name = args.task

    file_name = f'train_tc_{model_dict[args.model]}_{task_name}.csv' if not args.eval else f'eval_tc_{model_dict[args.model]}_{task_name}.csv'
    engine = Engine(
        task_name=task_name,
        model_ckt=args.model,
        ratio=float(args.ratio),
        algo=args.algo,
        enable_log=not args.eval,
        trained=args.eval,
        alpha=float(args.alpha)
    )
    engine.init_logger()
    if args.eval:
        metrics = engine.evaluate()
    else:
        metrics = engine.train(num_epochs=10)
            
    abs_path =f'{os.getcwd()}/outputs/tc_outputs/'
    if not os.path.exists(abs_path):
        os.makedirs(abs_path, exist_ok=True)

    path = f'{abs_path}/{file_name}'
    if not pathlib.Path(path).is_file():
        head = "dataset,model,algo,gflops,ratio,acc,eval time,train time,alpha\n"
        with open(path, "a") as myfile:
            myfile.write(head)

    if metrics is not None:
        row = f'{args.task},{args.model},{args.algo},{metrics["gflops"]},{metrics["ratio"]},{metrics["acc"]},{metrics["eval time"]},{metrics["train time"]},{args.alpha}\n'
        with open(path, "a") as myfile:
            myfile.write(row)
                    
                

use std::fs;
use std::collections::HashSet;

#[derive(Debug)]
enum Operator {
    Acc,
    Jmp,
    Nop
}

fn parse_operator(op: &str) -> (Operator, i32) {
    let (opcode, operand) = op.split_once(' ').unwrap();
    let res: i32 = operand.parse().unwrap();

    match opcode {
        "acc" => (Operator::Acc, res),
        "jmp" => (Operator::Jmp, res),
        "nop" => (Operator::Nop, res),
        _ => panic!("Invalid opcode {opcode}")
    }
}

fn run_code(ops: &Vec<(Operator, i32)>) -> Result<i32, i32> {
    let mut accumulator = 0;
    let mut pc: usize = 0;

    let mut seen: HashSet<usize> = HashSet::new();

    loop {
        if seen.contains(&pc) {
            return Err(accumulator);
        } else if pc == ops.len() {
            return Ok(accumulator);
        }
        seen.insert(pc);

        let (opcode, operand) = &ops[pc];

        match opcode {
            Operator::Acc => {
                accumulator += *operand;
                pc += 1;
            },
            Operator::Jmp => {
                pc = (pc as i32 + operand) as usize;
            },
            Operator::Nop => {
                pc += 1;
            }
        }
    }
}

fn main() {
    let data = fs::read_to_string("input-08.txt").expect("Unable to read file");
    let mut ops: Vec<(Operator, i32)> = data.lines().map(|x| parse_operator(x)).collect();

    //Part 1
    let res = run_code(&ops);
    println!("{res:?}");

    //Part 2
    for i in 0..ops.len() {
        match ops[i] {
            (Operator::Acc, _) => {},
            (Operator::Nop, x) => {
                ops[i] = (Operator::Jmp, x);
                let res = run_code(&ops);
                if let Ok(val) = res {
                    println!("{val}");
                    break;
                }
                ops[i] = (Operator::Nop, x);
            },
            (Operator::Jmp, x) => {
                ops[i] = (Operator::Nop, x);
                let res = run_code(&ops);
                if let Ok(val) = res {
                    println!("{val}");
                    break;
                }
                ops[i] = (Operator::Jmp, x);
            }
        }
    }
}
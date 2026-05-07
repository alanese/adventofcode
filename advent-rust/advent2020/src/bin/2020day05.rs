use std::fs;
use std::collections::HashSet;

fn pass_id(pass: &str) -> i32 {
    let mut row = 0;
    for chr in pass[0..7].chars() {
        match chr {
            'F' => row = row*2,
            'B' => row = row*2+1,
            _ => panic!("Invalid char {} in pass {}", chr, pass)
        }
    }

    let mut column = 0;
    for chr in pass[7..].chars() {
        match chr {
            'L' => column = column*2,
            'R' => column = column*2+1,
            _ => panic!("Invalid char {} in pass {}", chr, pass)
        }
    }

    8*row + column
}

fn main(){
    let data: String = fs::read_to_string("input-05.txt").expect("Unable to read file");
    let ids: HashSet<i32> = data.lines().map(|line| pass_id(line)).collect();

    let max_id: i32 = *ids.iter().max().unwrap();
    println!("{max_id}");

    for i in 1..max_id {
        if ids.contains(&(i+1))  && ids.contains(&(i-1)) && !ids.contains(&i) {
            println!("{i}");
            break;
        }
    }
}
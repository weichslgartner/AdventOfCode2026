
use std::collections::HashMap;

fn get_sorted_frequencies(nums: &[u32]) -> Vec<(u32)> {
    let mut cnt: HashMap<u32, u32> = HashMap::new();
    for &num in nums {
        *cnt.entry(num).or_insert(0) += 1;
    }
    let mut sorted: Vec<_> = cnt.into_iter().collect();
    sorted.sort_by_key(|a| a.1);
    sorted.into_iter().map(|(num, freq)| num)
        .collect()
}

fn part_1(sorted: &[u32]) -> u32 {
    sorted.iter().rev().take(3).product()
}

fn part_2(sorted: &[u32]) -> u32 {
    sorted.iter().take(3).product()
}

fn main() {
    let input = include_str!("../../../inputs/input_01.txt");

    let nums: Vec<u32> = input
        .lines()
        .map(|line| line.parse().unwrap())
        .collect();

    let sorted = get_sorted_frequencies(&nums);

    println!("Part 1: {}", part_1(&sorted));
    println!("Part 2: {}", part_2(&sorted));
}

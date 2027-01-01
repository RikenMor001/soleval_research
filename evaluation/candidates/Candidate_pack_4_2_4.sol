
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract Candidate_pack_4_2_4 {

    function pack_4_2(bytes4 left, bytes2 right) internal pure returns (bytes6 result) {
    return bytes6(bytes10(left) | (bytes10(right) >> 32));
}

    
    function pack(
        bytes4 left,
        bytes2 right
    ) external pure returns (bytes6) {
        return pack_4_2(left, right);
    }


}
